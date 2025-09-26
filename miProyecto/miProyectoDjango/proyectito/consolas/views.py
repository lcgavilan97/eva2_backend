from django.shortcuts import render, redirect, get_object_or_404
from django.http import Http404
from django.contrib import messages
from .models import Consola, Juego

def consolaVista(request):
    """Vista principal de inicio"""
    return render(request, 'templatesConsolas/inicio.html')

def consolaInformacion(request):
    """Vista para mostrar todas las consolas"""
    consolas_db = Consola.objects.all()
    consolas = {}
    for consola in consolas_db:
        consolas[consola.codigo] = [
            consola.nombre,
            consola.imagen,
            consola.tipo,
            consola.lanzamiento
        ]
    
    return render(request, 'templatesConsolas/consolaDatos.html', {'consolas': consolas})

def juegosConsola(request, consola_codigo):
    """Vista para mostrar juegos de una consola con filtros"""
    consola = get_object_or_404(Consola, codigo=consola_codigo)
    juegos = Juego.objects.filter(consola=consola).order_by('id')
    
    # Obtener filtros
    filtro_genero = request.POST.get('genero', '') if request.method == 'POST' else request.GET.get('genero', '')
    filtro_desarrollador = request.POST.get('desarrollador', '') if request.method == 'POST' else request.GET.get('desarrollador', '')
    
    # Aplicar filtros
    if filtro_genero:
        juegos = juegos.filter(genero__icontains=filtro_genero)
    if filtro_desarrollador:
        juegos = juegos.filter(desarrollador__icontains=filtro_desarrollador)
    
    # Obtener opciones para filtros
    generos_disponibles = Juego.objects.filter(consola=consola).values_list('genero', flat=True).distinct().order_by('genero')
    desarrolladores_disponibles = Juego.objects.filter(consola=consola).values_list('desarrollador', flat=True).distinct().order_by('desarrollador')
    
    data = {
        'consola_nombre': consola.nombre,
        'juegos': list(juegos),
        'consola_codigo': consola_codigo,
        'filtro_genero': filtro_genero,
        'filtro_desarrollador': filtro_desarrollador,
        'generos_disponibles': generos_disponibles,
        'desarrolladores_disponibles': desarrolladores_disponibles,
    }
    return render(request, 'templatesConsolas/juegosConsola.html', data)

def juegoDetalle(request, consola_codigo, juego_index):
    """Vista para mostrar detalle de un juego específico"""
    consola = get_object_or_404(Consola, codigo=consola_codigo)
    juegos = list(Juego.objects.filter(consola=consola).order_by('id'))
    
    if not (0 <= juego_index < len(juegos)):
        raise Http404("Juego no encontrado")

    data = {
        'juego': juegos[juego_index],
        'consola_nombre': consola.nombre,
        'consola_codigo': consola_codigo,
        'juego_index': juego_index,
    }
    return render(request, 'templatesConsolas/juegoDetalle.html', data)

def juegoAgregar(request, consola_codigo):
    """Vista para agregar un nuevo juego"""
    consola = get_object_or_404(Consola, codigo=consola_codigo)
    
    if request.method == 'POST':
        try:
            # Obtener datos del formulario
            titulo = request.POST.get('titulo', '').strip()
            genero = request.POST.get('genero', '').strip()
            lanzamiento = int(request.POST.get('lanzamiento', 2024))
            desarrollador = request.POST.get('desarrollador', '').strip()
            valoracion = request.POST.get('valoracion', '').strip()
            imagen = request.POST.get('imagen', '').strip()
            
            # Validaciones
            if not all([titulo, genero, desarrollador, valoracion, imagen]):
                messages.error(request, 'Todos los campos son obligatorios.')
                raise ValueError("Campos vacíos")
            
            if not (1970 <= lanzamiento <= 2030):
                messages.error(request, 'El año de lanzamiento debe estar entre 1970 y 2030.')
                raise ValueError("Año inválido")
            
            # Crear y guardar juego
            nuevo_juego = Juego.objects.create(
                consola=consola,
                titulo=titulo,
                genero=genero,
                lanzamiento=lanzamiento,
                desarrollador=desarrollador,
                valoracion=valoracion,
                imagen=imagen
            )
            
            messages.success(request, f'El juego "{nuevo_juego.titulo}" (ID: {nuevo_juego.id}) ha sido agregado exitosamente.')
            return redirect('juegos_consola', consola_codigo=consola_codigo)
            
        except ValueError:
            pass  
        except Exception as e:
            messages.error(request, f'Error al guardar en la base de datos: {str(e)}')
    
    data = {
        'consola_nombre': consola.nombre,
        'consola_codigo': consola_codigo
    }
    return render(request, 'templatesConsolas/juegoAgregar.html', data)

def juegoEditar(request, consola_codigo, juego_index):
    """Vista para editar un juego existente"""
    consola = get_object_or_404(Consola, codigo=consola_codigo)
    juegos = list(Juego.objects.filter(consola=consola).order_by('id'))
    
    if not (0 <= juego_index < len(juegos)):
        raise Http404("Juego no encontrado")
    
    juego = juegos[juego_index]
    
    if request.method == 'POST':
        try:
            # Actualizar datos
            juego.titulo = request.POST.get('titulo', '').strip()
            juego.genero = request.POST.get('genero', '').strip()
            juego.lanzamiento = int(request.POST.get('lanzamiento', juego.lanzamiento))
            juego.desarrollador = request.POST.get('desarrollador', '').strip()
            juego.valoracion = request.POST.get('valoracion', '').strip()
            juego.imagen = request.POST.get('imagen', '').strip()
            
            # Validaciones
            if not all([juego.titulo, juego.genero, juego.desarrollador, juego.valoracion, juego.imagen]):
                messages.error(request, 'Todos los campos son obligatorios.')
                raise ValueError("Campos vacíos")
            
            juego.save()
            messages.success(request, f'El juego "{juego.titulo}" ha sido actualizado exitosamente.')
            return redirect('juego_detalle', consola_codigo=consola_codigo, juego_index=juego_index)
            
        except ValueError:
            pass 
        except Exception as e:
            messages.error(request, f'Error inesperado: {str(e)}')
    
    data = {
        'juego': juego,
        'consola_nombre': consola.nombre,
        'consola_codigo': consola_codigo,
        'juego_index': juego_index
    }
    return render(request, 'templatesConsolas/juegoEditar.html', data)

def juegoEliminar(request, consola_codigo, juego_index):
    """Vista para eliminar un juego"""
    consola = get_object_or_404(Consola, codigo=consola_codigo)
    juegos = list(Juego.objects.filter(consola=consola).order_by('id'))
    
    if not (0 <= juego_index < len(juegos)):
        raise Http404("Juego no encontrado")
    
    juego = juegos[juego_index]
    
    if request.method == 'POST':
        try:
            titulo_eliminado = juego.titulo
            juego_id = juego.id
            juego.delete()
            messages.success(request, f'El juego "{titulo_eliminado}" (ID: {juego_id}) ha sido eliminado exitosamente.')
            return redirect('juegos_consola', consola_codigo=consola_codigo)
        except Exception as e:
            messages.error(request, f'Error al eliminar el juego: {str(e)}')
            return redirect('juego_detalle', consola_codigo=consola_codigo, juego_index=juego_index)
    
    data = {
        'juego': juego,
        'consola_nombre': consola.nombre,
        'consola_codigo': consola_codigo,
        'juego_index': juego_index
    }
    return render(request, 'templatesConsolas/juegoEliminar.html', data)