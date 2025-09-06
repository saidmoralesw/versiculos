from django.db import models
from django.contrib.auth.models import User

class Versiculo(models.Model):
    libro = models.CharField(max_length=100)
    capitulo = models.IntegerField()
    versiculo = models.IntegerField()
    texto = models.TextField()

    def __str__(self):
        return f"{self.libro} {self.capitulo}:{self.versiculo}"

class Puntuacion(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    puntos = models.IntegerField(default=0)
    fecha = models.DateTimeField(auto_now_add=True)
