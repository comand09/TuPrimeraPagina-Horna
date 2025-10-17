from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('agregar/categoria/', views.agregar_categoria, name='agregar_categoria'),
    path('agregar/plato/', views.agregar_plato, name='agregar_plato'),
    path('agregar/reserva/', views.agregar_reserva, name='agregar_reserva'),
    path('buscar/', views.buscar_platos, name='buscar_platos'),
]
