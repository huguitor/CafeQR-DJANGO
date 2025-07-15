#/cafeqr/productos/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductoViewSet, menu_publico

router = DefaultRouter()
router.register(r'productos', ProductoViewSet)

urlpatterns = [
    path('menu/', menu_publico, name='menu-publico'),
    path('', include(router.urls)),
]

