from django.urls import path
from .views import Inicio,Agregar, Modificar

urlpatterns = [
    path('',Inicio, name='Inicio'),
    path('Agregar/',Agregar, name='Agregar'),
    path('Modificar/<codigo>',Modificar, name='Modificar'),
]
