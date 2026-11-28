from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings

from .forms import FormularioRegistro


def registro(request):
    if request.user.is_authenticated:
        return redirect('inicio')

    if request.method == 'POST':
        form = FormularioRegistro(request.POST)
        if form.is_valid():
            user = form.save()
            enviar_bienvenida(user)
            login(request, user)
            messages.success(request, f"¡Bienvenido, {user.username}!")
            return redirect('inicio')
    else:
        form = FormularioRegistro()

    return render(request, 'usuarios/registro.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('inicio')

    if request.method == 'POST':
        usuario = request.POST.get('username')
        clave = request.POST.get('password')
        user = authenticate(request, username=usuario, password=clave)
        if user is not None:
            login(request, user)
            messages.success(request, f"¡Hola de nuevo, {user.username}!")
            next_url = request.GET.get('next', 'inicio')
            return redirect(next_url)
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')

    return render(request, 'usuarios/login.html')


def logout_view(request):
    logout(request)
    messages.info(request, 'Sesión cerrada. ¡Vuelve pronto!')
    return redirect('inicio')


# Correo de bienvenida
def enviar_bienvenida(user):
    try:
        cuerpo = (
            f"Hola {user.username},\n\n"
            "Gracias por registrarte en nuestra tienda en línea. "
            "Ya puedes agregar productos al carrito y hacer pedidos.\n\n"
            "Fix Mante — Hojalatería y Pintura\n"
            f"{settings.TALLER_DIRECCION}"
        )
        send_mail(
            '¡Bienvenido a Fix Mante!',
            cuerpo,
            settings.DEFAULT_FROM_EMAIL,
            [user.email],
            fail_silently=True,
        )
    except Exception:
        pass
