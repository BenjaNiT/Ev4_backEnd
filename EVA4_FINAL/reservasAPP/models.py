from django.db import models

# Create your models here.

class EstadoReserva(models.Model):
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.nombre

class Reserva(models.Model):
    id = models.AutoField(primary_key=True)
    nombre_cliente = models.CharField(max_length=50)
    telefono = models.CharField(max_length=9)
    fecha_reserva = models.DateField()
    hora_reserva = models.TimeField()
    cantidad_personas = models.PositiveIntegerField()
    estado = models.ForeignKey(EstadoReserva, on_delete=models.PROTECT, related_name="reservas")
    observacion = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Reserva {self.id} - {self.nombre_cliente}"
    

