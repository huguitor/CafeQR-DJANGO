# /cafeqr/pedidos/serializers.py
from rest_framework import serializers
from .models import Pedido, ItemPedido
from productos.models import Producto
from productos.serializers import ProductoSerializer

class ItemPedidoSerializer(serializers.ModelSerializer):
    producto = ProductoSerializer(read_only=True)
    producto_id = serializers.PrimaryKeyRelatedField(
        queryset=Producto.objects.all(), source='producto', write_only=True
    )
    estado = serializers.ChoiceField(choices=ItemPedido._meta.get_field('estado').choices, required=False)
    precio_unitario = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)  # <--- Esto

    class Meta:
        model = ItemPedido
        fields = ['id', 'producto', 'producto_id', 'cantidad', 'precio_unitario', 'estado']

class PedidoSerializer(serializers.ModelSerializer):
    items = ItemPedidoSerializer(many=True)
    total = serializers.SerializerMethodField()

    class Meta:
        model = Pedido
        fields = ['id', 'mesa', 'estado', 'creado', 'items', 'total']
        read_only_fields = ['estado', 'creado']

    def get_total(self, obj):
        return sum(item.subtotal() for item in obj.items.all())

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        pedido = Pedido.objects.create(**validated_data)
        for item_data in items_data:
            producto = item_data['producto']
            ItemPedido.objects.create(
                pedido=pedido,
                producto=producto,
                cantidad=item_data['cantidad'],
                precio_unitario=producto.precio,
                estado=item_data.get('estado', 'pendiente')
            )
        return pedido

