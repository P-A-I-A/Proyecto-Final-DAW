from django.db import models
from django.core.validators import MinValueValidator


class Producto(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    imagen = models.ImageField(upload_to='productos/', blank=True, null=True)
    imagen_externa = models.URLField(
        max_length=500, blank=True,
        help_text='URL de imagen externa si no se sube un archivo'
    )
    stock = models.PositiveIntegerField(default=0)
    activo = models.BooleanField(default=True)
    creado = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['nombre']

    def __str__(self):
        return self.nombre

    @property
    def imagen_url(self):
        if self.imagen:
            return self.imagen.url
        if self.imagen_externa:
            return self.imagen_externa
        nombre_limpio = self.nombre.replace(' ', '+')
        return f"https://placehold.co/400x400/0d2b45/f5c800/png?text={nombre_limpio}"


class Pedido(models.Model):
    ESTADOS = [
        ('nuevo', 'Nuevo'),
        ('confirmado', 'Confirmado'),
        ('entregado', 'Entregado'),
        ('cancelado', 'Cancelado'),
    ]

    # Datos del cliente
    nombre_cliente = models.CharField(max_length=120)
    telefono = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    direccion = models.CharField(max_length=300, blank=True)
    notas = models.TextField(blank=True)

    fecha = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='nuevo')

    class Meta:
        ordering = ['-fecha']

    def __str__(self):
        return f'Pedido #{self.pk} — {self.nombre_cliente}'

    def calcular_total(self):
        total = 0
        for item in self.items.all():
            total = total + item.subtotal()
        return total


class PedidoItem(models.Model):
    pedido = models.ForeignKey(Pedido, related_name='items', on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    cantidad = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f'{self.cantidad} × {self.producto.nombre}'

    def subtotal(self):
        return self.cantidad * self.precio_unitario
