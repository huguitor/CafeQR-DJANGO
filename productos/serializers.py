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
        
# --- ¡CAMBIO AQUÍ! ---
class ProductoMenuSerializer(serializers.ModelSerializer):
    # Opción 1: Simplemente usar la miniatura directamente
    # Cambia 'foto_principal' por 'foto_principal_thumb' en los fields.
    # Esta es la opción más sencilla si siempre quieres la miniatura.
    # class Meta:
    #     model = Producto
    #     fields = ['id', 'nombre', 'precio', 'foto_principal_thumb'] # <--- CAMBIADO

    # Opción 2: Usar un SerializerMethodField (más flexible, recomendado)
    # Permite controlar qué URL de imagen se envía, incluso si la miniatura no existe
    imagen_url = serializers.SerializerMethodField()

    class Meta:
        model = Producto
        fields = ['id', 'nombre', 'precio', 'imagen_url'] # <--- CAMBIADO a 'imagen_url'

    def get_imagen_url(self, obj):
        # Prefiere la miniatura si existe, de lo contrario, la foto principal.
        # Esto te da robustez si por alguna razón no se generó el thumbnail.
        if obj.foto_principal_thumb and obj.foto_principal_thumb.url:
            return obj.foto_principal_thumb.url
        elif obj.foto_principal and obj.foto_principal.url:
            return obj.foto_principal.url
        # Puedes retornar una URL de imagen por defecto si no hay ninguna
        return '/static/img/placeholder_producto.png' # Asegúrate de que esta ruta exista en tu STATIC_URL