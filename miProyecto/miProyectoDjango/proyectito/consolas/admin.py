from django.contrib import admin
from .models import Consola, Juego

@admin.register(Consola)
class ConsolaAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'tipo', 'lanzamiento')
    list_filter = ('tipo', 'lanzamiento')
    search_fields = ('nombre', 'tipo')
    ordering = ('codigo',)

@admin.register(Juego)
class JuegoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'consola', 'genero', 'lanzamiento', 'valoracion')
    list_filter = ('consola', 'genero', 'lanzamiento')
    search_fields = ('titulo', 'desarrollador')
    ordering = ('consola', 'titulo')
    list_select_related = ('consola',)
