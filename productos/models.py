# /cafeqr/productos/models.py
from django.db import models
from .constantes import ORDEN_CATEGORIAS as CATEGORIAS
from PIL import Image
import os

SECTORES = [
    ('barra', 'Barra'),
    ('cocina', 'Cocina'),
]

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    categoria = models.CharField(max_length=20, choices=CATEGORIAS)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    sector = models.CharField(max_length=10, choices=SECTORES)
    disponible = models.BooleanField(default=True)
    foto_principal = models.ImageField(upload_to='productos/fotos_principales/', null=True, blank=True)
    foto_principal_thumb = models.ImageField(upload_to='productos/fotos_principales/thumbs/', null=True, blank=True, editable=False)

    def __str__(self):
        return f"{self.nombre} (${self.precio})"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        if self.foto_principal:
            img_path = self.foto_principal.path
            thumb_dir = os.path.join(os.path.dirname(img_path), 'thumbs')
            os.makedirs(thumb_dir, exist_ok=True)

            thumb_path = os.path.join(thumb_dir, os.path.basename(img_path))

            img = Image.open(img_path)
            img.thumbnail((400, 400), Image.ANTIALIAS)
            img.save(thumb_path)

            self.foto_principal_thumb.name = os.path.join(
                'productos/fotos_principales/thumbs',
                os.path.basename(img_path)
            )

            super().save(update_fields=['foto_principal_thumb'])


class FotoProducto(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='fotos')
    imagen = models.ImageField(upload_to='productos/galeria/')
    descripcion = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"Foto de {self.producto.nombre}"
