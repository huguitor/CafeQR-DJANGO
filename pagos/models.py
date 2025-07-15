#/cafeqr/pagos/models.py
from django.db import models
from pedidos.models import Pedido

METODOS_PAGO = [
    ('efectivo', 'Efectivo'),
    ('tarjeta', 'Tarjeta'),
    ('mp', 'Mercado Pago'),
]

class Pago(models.Model):
    pedido = models.OneToOneField(Pedido, on_delete=models.CASCADE, related_name='pago')
    metodo = models.CharField(max_length=20, choices=METODOS_PAGO)
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    entregado = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    vuelto = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    creado = models.DateTimeField(auto_now_add=True)

    def calcular_vuelto(self):
        if self.entregado and self.entregado > self.monto:
            return self.entregado - self.monto
        return 0

    def save(self, *args, **kwargs):
        self.vuelto = self.calcular_vuelto()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Pago de Pedido {self.pedido.id} - {self.metodo} - ${self.monto}"

