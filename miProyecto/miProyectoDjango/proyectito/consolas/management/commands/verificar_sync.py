from django.core.management.base import BaseCommand
from django.db import connection
from consolas.models import Consola, Juego

class Command(BaseCommand):
    help = 'Verificar sincronización con la base de datos MySQL'

    def handle(self, *args, **options):
        self.stdout.write("=== VERIFICACIÓN DE SINCRONIZACIÓN CON MySQL ===\n")
        
        # Verificar conexión
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT VERSION()")
                version = cursor.fetchone()
                self.stdout.write(f"✓ Conectado a MySQL: {version[0]}")
        except Exception as e:
            self.stdout.write(f"✗ Error de conexión: {e}")
            return

        # Verificar consolas
        consolas_count = Consola.objects.count()
        self.stdout.write(f"✓ Consolas en base de datos: {consolas_count}")
        
        for consola in Consola.objects.all():
            juegos_count = Juego.objects.filter(consola=consola).count()
            self.stdout.write(f"  - {consola.nombre} ({consola.codigo}): {juegos_count} juegos")
        
        # Verificar juegos
        juegos_count = Juego.objects.count()
        self.stdout.write(f"✓ Total de juegos en base de datos: {juegos_count}")
        
        # Mostrar algunos juegos recientes
        self.stdout.write("\n=== ÚLTIMOS JUEGOS MODIFICADOS ===")
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT j.titulo, c.nombre as consola, j.id 
                    FROM juegos j 
                    JOIN consolas c ON j.consola_id = c.codigo 
                    ORDER BY j.id DESC 
                    LIMIT 5
                """)
                juegos = cursor.fetchall()
                for juego in juegos:
                    self.stdout.write(f"  - {juego[0]} ({juego[1]}) [ID: {juego[2]}]")
        except Exception as e:
            self.stdout.write(f"Error al consultar juegos: {e}")

        self.stdout.write(self.style.SUCCESS('\n✓ Verificación completada'))
