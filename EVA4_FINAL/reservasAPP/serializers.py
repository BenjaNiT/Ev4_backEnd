from rest_framework import serializers
from .models import Reserva, EstadoReserva

class ReservaSerializer(serializers.ModelSerializer):

    id = serializers.IntegerField(
        min_value=1,
        required=False  
    )

    nombre_cliente = serializers.CharField(
        min_length=3,
        max_length=100,
        error_messages={
            "min_length": "El nombre debe tener al menos 3 caracteres"
        }
    )

    telefono = serializers.CharField(
        min_length=8,
        max_length=15,
        error_messages={
            "min_length": "El teléfono debe tener al menos 8 dígitos"
        }
    )

    fecha_reserva = serializers.DateField(
        error_messages={
            "invalid": "La fecha debe tener formato YYYY-MM-DD"
        }
    )

    hora_reserva = serializers.TimeField(
        error_messages={
            "invalid": "La hora debe tener formato HH:MM"
        }
    )

    cantidad_personas = serializers.IntegerField(
        min_value=1,
        error_messages={
            "min_value": "Debe haber al menos 1 persona"
        }
    )

    estado = serializers.PrimaryKeyRelatedField(
        queryset=EstadoReserva.objects.all(),
        error_messages={
            "does_not_exist": "El estado seleccionado no existe",
            "incorrect_type": "El estado debe ser un ID válido"
        }
    )

    observacion = serializers.CharField(
        required=False,
        allow_blank=True,
        allow_null=True
    )

    class Meta:
        model = Reserva
        fields = "__all__"
