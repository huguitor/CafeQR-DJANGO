# /cafeqr/pedidos/views.py

from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.decorators import action

from .models import Pedido, ItemPedido, ESTADOS_ITEM
from .serializers import PedidoSerializer, ItemPedidoSerializer

class PedidoViewSet(viewsets.ModelViewSet):
    queryset = Pedido.objects.all().order_by('-creado')
    serializer_class = PedidoSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save()

    @action(detail=True, methods=['patch'])
    def actualizar_estado_item(self, request, pk=None):
        """
        Endpoint para actualizar el estado de un ítem del pedido.
        Recibe JSON con 'item_id' y 'estado'.
        """
        pedido = self.get_object()
        item_id = request.data.get('item_id')
        nuevo_estado = request.data.get('estado')

        if not item_id or not nuevo_estado:
            return Response(
                {'error': 'Se requieren item_id y estado.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            item = pedido.items.get(id=item_id)
        except ItemPedido.DoesNotExist:
            return Response(
                {'error': 'Item no encontrado en el pedido.'},
                status=status.HTTP_404_NOT_FOUND
            )

        if nuevo_estado not in dict(ESTADOS_ITEM):
            return Response(
                {'error': 'Estado inválido.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        item.estado = nuevo_estado
        item.save()

        return Response(
            {'mensaje': 'Estado del ítem actualizado.', 'item': ItemPedidoSerializer(item).data},
            status=status.HTTP_200_OK
        )

