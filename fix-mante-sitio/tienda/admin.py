from django.contrib import admin
from .models import Producto, Pedido, PedidoItem


class PedidoItemInline(admin.TabularInline):
    model = PedidoItem
    extra = 0


class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'stock', 'activo')
    list_filter = ('activo',)
    search_fields = ('nombre',)


class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre_cliente', 'telefono', 'total', 'estado', 'fecha')
    list_filter = ('estado', 'fecha')
    search_fields = ('nombre_cliente', 'telefono')
    inlines = [PedidoItemInline]


admin.site.register(Producto, ProductoAdmin)
admin.site.register(Pedido, PedidoAdmin)
admin.site.register(PedidoItem)
