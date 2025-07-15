#/cafeqr/productos/admin.py
from django.contrib import admin
from .models import Producto, FotoProducto
class FotoProductoInline(admin.TabularInline):
    model = FotoProducto
    extra = 1
@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'precio', 'sector', 'disponible')
    list_editable = ('disponible',)
    list_filter = ('categoria', 'sector', 'disponible')
    search_fields = ('nombre',)
    inlines = [FotoProductoInline]

admin.site.register(FotoProducto)
