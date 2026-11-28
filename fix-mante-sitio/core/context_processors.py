from django.conf import settings


def configuracion_taller(request):
    carrito_data = request.session.get(settings.CARRITO_SESSION_ID, {})
    total_items = 0
    if isinstance(carrito_data, dict):
        for cantidad in carrito_data.values():
            total_items = total_items + cantidad

    return {
        'TALLER_WHATSAPP': settings.TALLER_WHATSAPP,
        'TALLER_EMAIL': settings.TALLER_EMAIL,
        'TALLER_TELEFONO': settings.TALLER_TELEFONO,
        'TALLER_DIRECCION': settings.TALLER_DIRECCION,
        'TALLER_LATITUD': settings.TALLER_LATITUD,
        'TALLER_LONGITUD': settings.TALLER_LONGITUD,
        'carrito_total_items': total_items,
    }
