import urllib.parse
from decimal import Decimal

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.http import require_POST

from .models import Producto, Pedido, PedidoItem
from .cart import Carrito
from .forms import FormularioCheckout


def catalogo(request):
    productos = Producto.objects.filter(activo=True, stock__gt=0)
    context = {
        'productos': productos
    }
    return render(request, 'tienda/catalogo.html', context)


# Carrito

@require_POST
def agregar_al_carrito(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id, activo=True)
    cantidad = request.POST.get('cantidad', 1)
    try:
        cantidad = int(cantidad)
    except ValueError:
        cantidad = 1

    carrito = Carrito(request)
    carrito.agregar(producto, cantidad)

    # Si la petición es por ajax
    if request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'ok': True,
            'total_items': len(carrito),
            'mensaje': f"{producto.nombre} agregado al carrito",
        })

    messages.success(request, f"{producto.nombre} agregado al carrito.")
    return redirect('tienda')


@require_POST
def actualizar_cantidad(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    cantidad = request.POST.get('cantidad', 1)
    try:
        cantidad = int(cantidad)
    except ValueError:
        cantidad = 1

    carrito = Carrito(request)
    carrito.actualizar_cantidad(producto, cantidad)
    return redirect('ver_carrito')


@require_POST
def eliminar_del_carrito(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    carrito = Carrito(request)
    carrito.eliminar(producto)
    messages.info(request, f"{producto.nombre} eliminado del carrito.")
    return redirect('ver_carrito')


@require_POST
def vaciar_carrito(request):
    carrito = Carrito(request)
    carrito.vaciar()
    messages.info(request, "Carrito vaciado.")
    return redirect('tienda')


def ver_carrito(request):
    carrito = Carrito(request)
    return render(request, 'tienda/carrito.html', {'carrito': carrito})


# Checkout

def checkout(request):
    carrito = Carrito(request)
    if carrito.esta_vacio():
        messages.warning(request, "Tu carrito está vacío.")
        return redirect('tienda')

    if request.method == 'POST':
        form = FormularioCheckout(request.POST)
        if form.is_valid():
            datos = form.cleaned_data

            # Crear pedido
            pedido = Pedido.objects.create(
                nombre_cliente=datos['nombre'],
                telefono=datos['telefono'],
                email=datos.get('email', ''),
                direccion=datos.get('direccion', ''),
                notas=datos.get('notas', ''),
            )

            # Guardar items del pedido y descontar stock
            for item in carrito:
                PedidoItem.objects.create(
                    pedido=pedido,
                    producto=item['producto'],
                    cantidad=item['cantidad'],
                    precio_unitario=item['precio_unitario'],
                )
                prod = item['producto']
                nuevo_stock = prod.stock - item['cantidad']
                if nuevo_stock < 0:
                    nuevo_stock = 0
                prod.stock = nuevo_stock
                prod.save()

            pedido.total = pedido.calcular_total()
            pedido.save()

            # Enviar correos de aviso
            enviar_notificacion_pedido(pedido)

            # Limpiar carrito
            carrito.vaciar()

            # Enlace de WhatsApp
            url_whatsapp = generar_link_whatsapp(pedido)
            return render(request, 'tienda/pedido_confirmado.html', {
                'pedido': pedido,
                'url_whatsapp': url_whatsapp,
            })
    else:
        # Prellenar datos si el usuario inició sesión
        initial = {}
        if request.user.is_authenticated:
            nombre = request.user.username
            if request.user.first_name:
                nombre = request.user.get_full_name()
            initial = {
                'nombre': nombre,
                'email': request.user.email,
            }
        form = FormularioCheckout(initial=initial)

    return render(request, 'tienda/checkout.html', {
        'form': form,
        'carrito': carrito,
    })


def detalle_pedido(request, pedido_id):
    pedido = get_object_or_404(Pedido, pk=pedido_id)
    return render(request, 'tienda/detalle_pedido.html', {'pedido': pedido})


# Helpers

def enviar_notificacion_pedido(pedido):
    lineas = []
    for item in pedido.items.all():
        lineas.append(f"• {item.cantidad} x {item.producto.nombre} (${item.precio_unitario} c/u) = ${item.subtotal()}")

    texto_productos = "\n".join(lineas)

    # Correo al taller
    cuerpo_taller = (
        f"Nuevo pedido #{pedido.pk}\n\n"
        f"Cliente: {pedido.nombre_cliente}\n"
        f"Teléfono: {pedido.telefono}\n"
        f"Correo: {pedido.email or '-'}\n"
        f"Dirección: {pedido.direccion or '-'}\n\n"
        f"Productos:\n{texto_productos}\n\n"
        f"Total: ${pedido.total} MXN"
    )
    try:
        send_mail(
            f"Nuevo pedido #{pedido.pk} - Fix Mante",
            cuerpo_taller,
            settings.DEFAULT_FROM_EMAIL,
            [settings.TALLER_EMAIL],
            fail_silently=True,
        )
    except Exception as e:
        print("Error al enviar correo al taller:", e)

    # Comprobante al cliente
    if pedido.email:
        cuerpo_cliente = (
            f"Hola {pedido.nombre_cliente},\n\n"
            f"Gracias por tu compra en Fix Mante.\n"
            f"Tu pedido #{pedido.pk} ha sido registrado con éxito.\n\n"
            f"Productos ordenados:\n{texto_productos}\n\n"
            f"Total a pagar: ${pedido.total} MXN\n\n"
            f"Teléfono de contacto: {pedido.telefono}\n"
            f"Dirección: {pedido.direccion or 'Retiro en taller / a convenir'}\n"
            f"Notas: {pedido.notas or 'Ninguna'}\n\n"
            f"Nos comunicaremos contigo para coordinar la entrega.\n"
            f"WhatsApp de Fix Mante: {settings.TALLER_TELEFONO}\n\n"
            f"Fix Mante — Hojalatería y Pintura"
        )
        try:
            send_mail(
                f"Comprobante de compra Pedido #{pedido.pk} - Fix Mante",
                cuerpo_cliente,
                settings.DEFAULT_FROM_EMAIL,
                [pedido.email],
                fail_silently=True,
            )
        except Exception as e:
            print("Error al enviar correo al cliente:", e)


def generar_link_whatsapp(pedido):
    lineas = []
    for item in pedido.items.all():
        lineas.append(f"• {item.cantidad} x {item.producto.nombre}")

    mensaje = (
        f"🛒 *Nuevo pedido #{pedido.pk} — Fix Mante*\n\n"
        f"👤 {pedido.nombre_cliente}\n"
        f"📱 {pedido.telefono}\n\n"
        f"📦 Productos:\n" + "\n".join(lineas) +
        f"\n\n💰 *Total: ${pedido.total}*"
    )
    if pedido.direccion:
        mensaje += f"\n📍 {pedido.direccion}"

    url = f"https://wa.me/{settings.TALLER_WHATSAPP}?text={urllib.parse.quote(mensaje)}"
    return url
