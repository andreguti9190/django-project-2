from django.db import models

# ----> Creamos Tablas
class Productos(models.Model):
    Codigo=models.AutoField(primary_key=True)
    Nombre=models.TextField(max_length=30)
    Precio=models.FloatField()
    Stock=models.IntegerField()
    Descripcion=models.TextField(max_length=200)

    def __int__(self):
        return self.Codigo