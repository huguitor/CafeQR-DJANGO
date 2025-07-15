#/cafeqr/pagos/admin.py
from django.contrib import admin
from .models import Pago

class PagoAdmin(admin.ModelAdmin):
    list_display = ('id', 'pedido', 'metodo', 'monto', 'entregado', 'vuelto', 'creado')
    list_filter = ('metodo', 'creado')

admin.site.register(Pago, PagoAdmin)

