from django.shortcuts import render, redirect
from django.contrib import messages
from django.conf import settings

from .models import Servicio, ImagenGaleria, ConfiguracionTaller
from .forms import FormularioContacto


def inicio(request):
    servicios = Servicio.objects.filter(destacado=True)[:3]
    imagenes = ImagenGaleria.objects.filter(destacada=True)[:6]
    config = ConfiguracionTaller.objects.first()
    context = {
        'servicios': servicios,
        'imagenes': imagenes,
        'config': config,
    }
    return render(request, 'core/inicio.html', context)


def servicios(request):
    todos = Servicio.objects.all()
    context = {
        'servicios': todos
    }
    return render(request, 'core/servicios.html', context)


def galeria(request):
    imagenes = ImagenGaleria.objects.all()
    return render(request, 'core/galeria.html', {'imagenes': imagenes})


def contacto(request):
    config = ConfiguracionTaller.objects.first()

    if request.method == 'POST':
        form = FormularioContacto(request.POST)
        if form.is_valid():
            try:
                form.enviar_correo()
                messages.success(request, '¡Mensaje enviado! Te contactaremos lo antes posible.')
            except Exception:
                messages.error(
                    request,
                    f'No se pudo enviar el correo. Intenta por WhatsApp al {settings.TALLER_TELEFONO}.'
                )
            return redirect('contacto')
    else:
        form = FormularioContacto()

    context = {
        'form': form,
        'config': config,
    }
    return render(request, 'core/contacto.html', context)
