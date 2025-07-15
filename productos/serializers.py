#cafeqr/productos/serializers.py
from rest_framework import serializers
from .models import Producto, FotoProducto

class FotoProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = FotoProducto
        fields = ['id', 'imagen', 'descripcion']

class ProductoSerializer(serializers.ModelSerializer):
    fotos = FotoProductoSerializer(many=True, read_only=True)

    class Meta:
        model = Producto
        fields = '__all__'
        
class ProductoMenuSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = ['id', 'nombre', 'precio', 'foto_principal']
