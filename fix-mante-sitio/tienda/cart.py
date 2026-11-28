from decimal import Decimal
from django.conf import settings
from .models import Producto


class Carrito:
    def __init__(self, request):
        self.session = request.session
        carrito = self.session.get(settings.CARRITO_SESSION_ID)
        if carrito is None:
            carrito = {}
            self.session[settings.CARRITO_SESSION_ID] = carrito
        self.carrito = carrito

    def agregar(self, producto, cantidad=1):
        pid = str(producto.id)
        if pid not in self.carrito:
            self.carrito[pid] = 0
        self.carrito[pid] = self.carrito[pid] + cantidad
        if self.carrito[pid] > producto.stock:
            self.carrito[pid] = producto.stock
        self.guardar()

    def actualizar_cantidad(self, producto, cantidad):
        pid = str(producto.id)
        if cantidad <= 0:
            self.eliminar(producto)
        else:
            if cantidad > producto.stock:
                self.carrito[pid] = producto.stock
            else:
                self.carrito[pid] = cantidad
            self.guardar()

    def eliminar(self, producto):
        pid = str(producto.id)
        if pid in self.carrito:
            del self.carrito[pid]
            self.guardar()

    def vaciar(self):
        self.carrito = {}
        self.session[settings.CARRITO_SESSION_ID] = {}
        self.session.modified = True

    def guardar(self):
        self.session.modified = True

    def __iter__(self):
        pids = list(self.carrito.keys())
        productos = Producto.objects.filter(id__in=pids, activo=True)

        for prod in productos:
            pid = str(prod.id)
            cantidad = self.carrito.get(pid, 0)
            if cantidad > 0:
                subtotal = prod.precio * cantidad
                yield {
                    'producto': prod,
                    'cantidad': cantidad,
                    'precio_unitario': prod.precio,
                    'subtotal': subtotal,
                }

    def __len__(self):
        total = 0
        for cant in self.carrito.values():
            total = total + cant
        return total

    def get_total(self):
        total = Decimal('0.00')
        for item in self:
            total = total + Decimal(str(item['subtotal']))
        return total

    def esta_vacio(self):
        return len(self.carrito) == 0
