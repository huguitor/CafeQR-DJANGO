# /cafeqr/pedidos/admin.py

from django.contrib import admin
from .models import Pedido, ItemPedido

class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'mesa', 'estado', 'creado')
    list_filter = ('estado',)
    search_fields = ('mesa__numero',)
    date_hierarchy = 'creado'

class ItemPedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'pedido', 'producto', 'cantidad', 'estado')
    list_filter = ('estado', 'producto')

admin.site.register(Pedido, PedidoAdmin)
admin.site.register(ItemPedido, ItemPedidoAdmin)
