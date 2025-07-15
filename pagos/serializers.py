#/cafeqr/pagos/serializers.py
from rest_framework import serializers
from .models import Pago

class PagoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pago
        fields = ['id', 'pedido', 'metodo', 'monto', 'entregado', 'vuelto', 'creado']
        read_only_fields = ['vuelto', 'creado']
