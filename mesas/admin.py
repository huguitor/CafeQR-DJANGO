#/cafeqr/mesas/admin.py
from django.contrib import admin
from .models import Mesa
from django.utils.html import format_html

class MesaAdmin(admin.ModelAdmin):
    list_display = ('numero', 'ver_qr')

    def ver_qr(self, obj):
        if obj.qr_code:
            return format_html('<img src="{}" width="100" />', obj.qr_code.url)
        return "No QR"
    ver_qr.short_description = "Código QR"

admin.site.register(Mesa, MesaAdmin)

