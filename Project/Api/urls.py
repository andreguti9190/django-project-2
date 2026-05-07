from django.urls import path
from .views import Inicio,Agregar

urlpatterns = [
    path('',Inicio, name='Inicio'),
    path('Agregar/',Agregar, name='Agregar'),
]
