#/cafeqr/usuarios/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

ROLES = [
    ('admin', 'Administrador'),
    ('cocina', 'Cocina'),
    ('barra', 'Barra'),
]

class User(AbstractUser):
    rol = models.CharField(max_length=20, choices=ROLES, default='barra')

    def __str__(self):
        return f"{self.username} ({self.rol})"
