from django.urls import path
from . import views

app_name = "juego"

urlpatterns = [
    path("", views.inicio, name="inicio"),
]
