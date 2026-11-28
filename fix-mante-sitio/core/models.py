from django.db import models


class Servicio(models.Model):
    titulo = models.CharField(max_length=120)
    descripcion = models.TextField()
    precio_desde = models.CharField(
        max_length=50, blank=True, default='',
        help_text='Ej. Desde $1,500'
    )
    icono = models.CharField(
        max_length=20, blank=True, default='🔧',
        help_text='Emoji o símbolo que representa el servicio'
    )
    destacado = models.BooleanField(
        default=False,
        help_text='Aparece en la sección de servicios de la página de inicio'
    )
    orden = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['orden', 'titulo']
        verbose_name = 'Servicio'
        verbose_name_plural = 'Servicios'

    def __str__(self):
        return self.titulo


class ImagenGaleria(models.Model):
    titulo = models.CharField(max_length=150, blank=True)
    imagen = models.ImageField(upload_to='galeria/', blank=True, null=True)
    imagen_url = models.URLField(
        max_length=500, blank=True,
        help_text='URL externa si no se sube un archivo directamente'
    )
    categoria = models.CharField(
        max_length=50, blank=True, default='cabina',
        help_text='Categoría para filtros: cabina, recepcion, etc.'
    )
    descripcion = models.CharField(max_length=250, blank=True)
    fecha = models.DateField(auto_now_add=True)
    destacada = models.BooleanField(default=False)

    class Meta:
        ordering = ['-fecha']
        verbose_name = 'Imagen de galería'
        verbose_name_plural = 'Galería'

    def __str__(self):
        return self.titulo or f'Imagen {self.pk}'

    @property
    def get_url(self):
        if self.imagen:
            return self.imagen.url
        if self.imagen_url:
            return self.imagen_url
        return 'https://placehold.co/600x400/0d2b45/f5c800/png?text=Fix+Mante'


class ConfiguracionTaller(models.Model):
    nombre = models.CharField(max_length=120, default='Fix Mante')
    eslogan = models.CharField(max_length=200, blank=True)
    telefono = models.CharField(max_length=30, blank=True)
    whatsapp = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)
    direccion = models.CharField(max_length=300, blank=True)
    latitud = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitud = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    horario = models.CharField(max_length=200, blank=True)
    mensaje_bienvenida = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Configuración del taller'
        verbose_name_plural = 'Configuración del taller'

    def __str__(self):
        return self.nombre
