from django.shortcuts import render
from .models import Versiculo
import random

def inicio(request):
    versiculos = Versiculo.objects.all()
    if not versiculos.exists():
        return render(request, "juego/error.html", {"mensaje": "No hay versículos cargados todavía."})

    versiculo = random.choice(versiculos)
    opciones = list(Versiculo.objects.exclude(id=versiculo.id))
    if len(opciones) >= 2:
        opciones = random.sample(opciones, 2)
    else:
        opciones = opciones  # por si solo hay 1 o 0 más
    opciones.append(versiculo)
    random.shuffle(opciones)

    return render(request, "juego/inicio.html", {
        "pregunta": versiculo,
        "opciones": opciones
    })
