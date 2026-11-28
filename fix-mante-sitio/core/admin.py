from django.contrib import admin
from .models import Servicio, ImagenGaleria, ConfiguracionTaller


class ServicioAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'precio_desde', 'destacado', 'orden')
    list_filter = ('destacado',)


class ImagenGaleriaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'categoria', 'fecha', 'destacada')
    list_filter = ('categoria', 'destacada')


class ConfiguracionTallerAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'telefono', 'email')


admin.site.register(Servicio, ServicioAdmin)
admin.site.register(ImagenGaleria, ImagenGaleriaAdmin)
admin.site.register(ConfiguracionTaller, ConfiguracionTallerAdmin)
