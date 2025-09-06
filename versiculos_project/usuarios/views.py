from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegistroForm

# Registro de usuario
def registro_view(request):
    if request.method == "POST":
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Cuenta creada con éxito. Ahora inicia sesión.")
            return redirect("usuarios:login")
        else:
            messages.error(request, "Por favor corrige los errores del formulario.")
    else:
        form = RegistroForm()
    return render(request, "usuarios/registro.html", {"form": form})

# Login de usuario
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("juego:inicio")
        else:
            messages.error(request, "Usuario o contraseña incorrectos.")
    else:
        form = AuthenticationForm()
    return render(request, "usuarios/login.html", {"form": form})

# Logout
def logout_view(request):
    logout(request)
    return redirect("usuarios:login")
