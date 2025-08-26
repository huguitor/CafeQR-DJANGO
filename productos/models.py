# /cafeqr/productos/models.py
from django.db import models
from .constantes import ORDEN_CATEGORIAS as CATEGORIAS
from PIL import Image
import os
from io import BytesIO # Necesario para manejar la imagen en memoria
from django.core.files.uploadedfile import InMemoryUploadedFile # Necesario para guardar la imagen en memoria
import sys # Necesario para sys.getsizeof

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
        # Flag para saber si la foto_principal fue cambiada o es un objeto nuevo
        # Es crucial para no procesar la imagen cada vez que se guarda cualquier otro campo
        procesar_imagen = False
        if self.pk: # Si el objeto ya existe
            try:
                original = Producto.objects.get(pk=self.pk)
                if original.foto_principal != self.foto_principal: # Compara si el archivo de imagen ha cambiado
                    procesar_imagen = True
            except Producto.DoesNotExist: # Debería ser un objeto nuevo si llega aquí sin PK
                procesar_imagen = True
        else: # Si es un objeto nuevo
            procesar_imagen = True

        # Primero, guarda el modelo sin procesar la imagen para que Django maneje la subida inicial
        # Esto permite que self.foto_principal.path sea accesible si es un archivo nuevo
        super().save(*args, **kwargs)

        if procesar_imagen and self.foto_principal:
            try:
                img = Image.open(self.foto_principal.path)

                # --- 1. Normalizar Orientación (basado en metadatos EXIF) ---
                if hasattr(img, '_getexif'):
                    try:
                        exif = img._getexif()
                        if exif is not None:
                            orientation = exif.get(0x0112)
                            if orientation:
                                if orientation == 2: img = img.transpose(Image.FLIP_LEFT_RIGHT)
                                elif orientation == 3: img = img.transpose(Image.ROTATE_180)
                                elif orientation == 4: img = img.transpose(Image.FLIP_TOP_BOTTOM)
                                elif orientation == 5: img = img.transpose(Image.ROTATE_90).transpose(Image.FLIP_LEFT_RIGHT)
                                elif orientation == 6: img = img.transpose(Image.ROTATE_270)
                                elif orientation == 7: img = img.transpose(Image.ROTATE_270).transpose(Image.FLIP_LEFT_RIGHT)
                                elif orientation == 8: img = img.transpose(Image.ROTATE_90)
                    except AttributeError:
                        pass # No hay metadatos EXIF o no se puede acceder

                # --- 2. Redimensionar (Normalizar Tamaño/Resolución) ---
                MAX_SIZE = (400, 400)
                if img.width > MAX_SIZE[0] or img.height > MAX_SIZE[1]:
                    img.thumbnail(MAX_SIZE, Image.Resampling.LANCZOS)

                # --- 3. Normalizar Formato y Calidad y guardar en memoria ---
                output_format = 'webp'
                output_quality = 85
                output = BytesIO()
                img.save(output, format=output_format, quality=output_quality)
                output.seek(0)

                # Crear un nuevo nombre para el archivo de miniatura con la extensión correcta
                original_filename = os.path.basename(self.foto_principal.name)
                name_without_ext = os.path.splitext(original_filename)[0]
                new_filename = f"{name_without_ext}.{output_format}"

                # Usa el método .save() del ImageField para guardar la nueva imagen en el campo
                # Esto es crucial para que la referencia en la DB y el archivo físico se manejen correctamente por Django.
                # El primer argumento es el nombre del archivo, el segundo es el objeto File.
                self.foto_principal_thumb.save(
                    new_filename,
                    InMemoryUploadedFile(
                        output,
                        'ImageField',
                        new_filename,
                        f'image/{output_format}',
                        sys.getsizeof(output),
                        None
                    ),
                    save=False # Importante: No llamar save() en el modelo aquí, ya lo hicimos al inicio.
                )
                # Si llegamos aquí, la miniatura se ha adjuntado al campo en memoria.
                # Ahora guardamos la instancia del modelo para que la referencia de la miniatura se persista en la DB.
                super().save(update_fields=['foto_principal_thumb'])

            except Exception as e:
                print(f"Error procesando imagen para {self.nombre} (ID: {self.pk}): {e}")
                # Opcional: Considera limpiar foto_principal_thumb si el procesamiento falla
                # self.foto_principal_thumb.delete(save=False) # Elimina el archivo si existe
                # self.foto_principal_thumb = None # Limpia la referencia en el modelo
                # super().save(update_fields=['foto_principal_thumb']) # Guarda el cambio
                # Esto podría ser útil para no dejar un producto con una miniatura "rota"

# ... (El resto de tus modelos, como FotoProducto, no cambia) ...

class FotoProducto(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='fotos')
    imagen = models.ImageField(upload_to='productos/galeria/')
    descripcion = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"Foto de {self.producto.nombre}"