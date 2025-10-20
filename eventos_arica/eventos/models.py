from django.db import models
from django.contrib.auth.models import User

class Eventos(models.Model):
    nombre = models.CharField(max_length=100)
    ubicacion = models.CharField(max_length=100)
    fecha = models.DateField(blank=False, null=False)
    descripcion = models.TextField(max_length=200)
    autor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='eventos_creados')
    asistentes = models.ManyToManyField(User, related_name='eventos_asistidos', blank=True)

    def __str__(self):
        return self.nombre

