from django.db import models

# Create your models here.

class Coffee(models.Model): 
    fecha = models.DateField()
    altitud = models.IntegerField()
    temperatura = models.IntegerField()
    precipitaciones = models.IntegerField()
    variedad = models.CharField(max_length=50)
    precio = models.IntegerField()


    def __str__(self):
        return f"{self.fecha} - {self.altitud} - ${self.precio}"    
