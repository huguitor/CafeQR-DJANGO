# /cafeqr/productos/views.py
from rest_framework import viewsets
from .models import Producto
from .serializers import ProductoSerializer, ProductoMenuSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from collections import defaultdict
from .constantes import ORDEN_CATEGORIAS

class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer


@api_view(['GET'])
@permission_classes([AllowAny])  # Permite acceso sin login
def menu_publico(request):
    productos = Producto.objects.filter(disponible=True)
    agrupados = defaultdict(list)

    for prod in productos:
        agrupados[prod.get_categoria_display()].append(ProductoMenuSerializer(prod).data)

    # Ordenar según ORDEN_CATEGORIAS
    orden = dict(ORDEN_CATEGORIAS)
    data_ordenada = {
        orden[clave]: agrupados[orden[clave]]
        for clave, _ in ORDEN_CATEGORIAS
        if orden[clave] in agrupados
    }

    return Response(data_ordenada)
