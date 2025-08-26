#/cafeqr/mesas/models.py
from django.db import models
from django.core.files import File
from io import BytesIO
import qrcode

class Mesa(models.Model):
    ESTADOS = [
        ('disponible', 'Disponible'),
        ('ocupada', 'Ocupada'),
        ('reservada', 'Reservada'),  # opcional
    ]

    numero = models.PositiveIntegerField(unique=True)
    descripcion = models.TextField(blank=True, null=True)
    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='disponible',
    )
   
    qr_code = models.ImageField(upload_to='qr_codes/', blank=True, null=True)

    def save(self, *args, **kwargs):
        # Generar la URL del QR
        if not self.qr_code or not self.pk:
            url = f"http://192.168.0.38:5173/mesa/{self.numero}/"  # cambiá esto al dominio real
            # Crear el QR
            qr_img = qrcode.make(url)
            buffer = BytesIO()
            qr_img.save(buffer, format='PNG')
            filename = f"mesa_{self.numero}.png"

            # Guardar el archivo en el campo
            self.qr_code.save(filename, File(buffer), save=False)

        super().save(*args, **kwargs)

    def __str__(self):
        return f"Mesa {self.numero} - {self.estado.capitalize()}"
