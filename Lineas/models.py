from django.db import models

# Create your models here.

class Pasajero(models.Model):
    dpi = models.IntegerField(primary_key=True)
    nombre = models.CharField(max_length=200, null=True)
    correo = models.CharField(max_length=200, null=True)
    
class Bus(models.Model):
    placa = models.CharField(primary_key=True)
    capacidad = models.CharField(max_length=30, null=True)
    
class Ruta(models.Model):
    origen = models.CharField(max_length=200)
    destino = models.CharField(max_length=200)
    precios = models.IntegerField(null=0)
    
class Viaje(models.Model):
    fecha = models.DateField()
    salida = models.CharField()
    bus =models.ForeignKey(Bus, on_delete=models.CASCADE)
    ruta =models.ForeignKey(Ruta, on_delete=models.CASCADE)
    
class Boleto(models.Model):
    no_asiento = models.IntegerField(null=True)
    viaje =models.ForeignKey(Viaje, on_delete=models.CASCADE)
    pasajero =models.ForeignKey(Pasajero, on_delete=models.CASCADE)