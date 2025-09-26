from django.contrib import admin
from django.urls import path
from consolas import views as viewsConsolas


urlpatterns = [
    path('admin/', admin.site.urls),

    path('',viewsConsolas.consolaVista,name="inicio"),
    path('informacionconsolas/',viewsConsolas.consolaInformacion,name="consolas"),
    path('consolas/<int:consola_codigo>/juegos/', viewsConsolas.juegosConsola, name='juegos_consola'),
    path('consolas/<int:consola_codigo>/juegos/agregar/', viewsConsolas.juegoAgregar, name='juego_agregar'),
    path('consolas/<int:consola_codigo>/juegos/<int:juego_index>/', viewsConsolas.juegoDetalle, name='juego_detalle'),
    path('consolas/<int:consola_codigo>/juegos/<int:juego_index>/editar/', viewsConsolas.juegoEditar, name='juego_editar'),
    path('consolas/<int:consola_codigo>/juegos/<int:juego_index>/eliminar/', viewsConsolas.juegoEliminar, name='juego_eliminar'),


 

    

]
