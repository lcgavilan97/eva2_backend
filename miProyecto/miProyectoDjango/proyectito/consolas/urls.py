from django.urls import path
from . import views

urlpatterns = [
    path('', views.consolaVista, name='inicio'), 
    path('consolas/', views.consolaInformacion, name='consola_datos'),
    path('consolas/<int:consola_codigo>/juegos/', views.juegosConsola, name='juegos_consola'),
]
