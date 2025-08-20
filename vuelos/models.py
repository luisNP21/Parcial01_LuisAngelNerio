from django.db import models


class Vuelo(models.Model):
    nombre = models.CharField(max_length=255)     
    tipo = models.CharField(max_length=255, default="General")        
    precio = models.FloatField(default=0)

    def __str__(self):
        return self.nombre






