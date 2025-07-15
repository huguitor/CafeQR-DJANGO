#/cafeqr/pedidos/models.py
from django.db import models
from mesas.models import Mesa
from productos.models import Producto

ESTADOS_PEDIDO = [
    ('pendiente', 'Pendiente'),
    ('en_preparacion', 'En preparación'),
    ('listo', 'Listo'),
    ('entregado', 'Entregado'),
    ('cobrado', 'Cobrado'),
    ('cancelado', 'Cancelado'),  # Agregado para pedidos cancelados
]

ESTADOS_ITEM = [
    ('pendiente', 'Pendiente'),
    ('en_preparacion', 'En preparación'),
    ('listo', 'Listo'),
    ('entregado', 'Entregado'),
    ('cancelado', 'Cancelado'),  # Agregado para ítems cancelados
]

class Pedido(models.Model):
    mesa = models.ForeignKey(Mesa, on_delete=models.CASCADE, related_name='pedidos', default=1)
    estado = models.CharField(max_length=20, choices=ESTADOS_PEDIDO, default='pendiente')
    creado = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pedido {self.id} - Mesa {self.mesa.numero} - Estado: {self.estado}"

class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='items')
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    cantidad = models.PositiveIntegerField(default=1)
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    estado = models.CharField(max_length=20, choices=ESTADOS_ITEM, default='pendiente')
    suspendido = models.BooleanField(default=False)  # Nuevo campo para suspender ítems

    def subtotal(self):
        return self.cantidad * self.precio_unitario

    def __str__(self):
        estado_display = f"{self.estado}{' (Suspendido)' if self.suspendido else ''}"
        return f"{self.cantidad} x {self.producto.nombre} ({estado_display})"
