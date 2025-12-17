from django.contrib import admin
from .models import Reserva

# Register your models here.
class reservaAdmin(admin.ModelAdmin):
    list_display = ['nombre_cliente','telefono','fecha_reserva','hora_reserva','cantidad_personas','estado','observacion']


admin.site.register(Reserva, reservaAdmin)