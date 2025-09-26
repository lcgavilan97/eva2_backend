from django.core.management.base import BaseCommand
from consolas.models import Consola, Juego

class Command(BaseCommand):
    help = 'Poblar la base de datos con consolas y juegos'

    def handle(self, *args, **options):
        # Crear consolas
        consolas_data = [
            {'codigo': 101, 'nombre': 'Gameboy', 'imagen': 'gameboy.jpg', 'tipo': 'Portátil', 'lanzamiento': 1989},
            {'codigo': 102, 'nombre': 'Nintendo 64', 'imagen': 'Wikipedia_N64_PAL.jpg', 'tipo': 'Consola de sobremesa', 'lanzamiento': 1996},
            {'codigo': 103, 'nombre': 'Gamecube', 'imagen': 'gamecube.jpg', 'tipo': 'Consola de sobremesa', 'lanzamiento': 2001},
            {'codigo': 104, 'nombre': 'Nintendo Wii', 'imagen': 'wii.jpg', 'tipo': 'Consola de sobremesa', 'lanzamiento': 2006},
            {'codigo': 105, 'nombre': 'Nintendo Switch', 'imagen': 'switch.jpg', 'tipo': 'Híbrida', 'lanzamiento': 2017},
        ]

        for consola_info in consolas_data:
            consola, created = Consola.objects.get_or_create(**consola_info)
            if created:
                self.stdout.write(f'Consola creada: {consola.nombre}')

        # Crear juegos
        juegos_data = {
            101: [
                {'titulo': 'Tetris', 'genero': 'Puzzle', 'imagen': 'tetris.jpg', 'lanzamiento': 1989, 'desarrollador': 'Alexey Pajitnov', 'valoracion': '9/10'},
                {'titulo': 'Super Mario Land', 'genero': 'Plataformas', 'imagen': 'supermarioland.jpg', 'lanzamiento': 1989, 'desarrollador': 'Nintendo R&D1', 'valoracion': '8/10'},
                {'titulo': 'The Legend of Zelda: Link\'s Awakening', 'genero': 'Aventura', 'imagen': 'zeldaawakening.jpg', 'lanzamiento': 1993, 'desarrollador': 'Nintendo EAD', 'valoracion': '10/10'},
                {'titulo': 'Pokémon Red', 'genero': 'RPG', 'imagen': 'pokemonred.jpg', 'lanzamiento': 1996, 'desarrollador': 'Game Freak', 'valoracion': '10/10'},
                {'titulo': 'Kirby\'s Dream Land', 'genero': 'Plataformas', 'imagen': 'kirbygameboy.jpg', 'lanzamiento': 1992, 'desarrollador': 'HAL Laboratory', 'valoracion': '8/10'},
            ],
            102: [
                {'titulo': 'Super Mario 64', 'genero': 'Plataformas', 'imagen': 'mario64.jpg', 'lanzamiento': 1996, 'desarrollador': 'Nintendo EAD', 'valoracion': '10/10'},
                {'titulo': 'The Legend of Zelda: Ocarina of Time', 'genero': 'Aventura', 'imagen': 'ocarina.jpg', 'lanzamiento': 1998, 'desarrollador': 'Nintendo EAD', 'valoracion': '10/10'},
                {'titulo': 'GoldenEye 007', 'genero': 'Shooter en primera persona', 'imagen': 'golden.jpg', 'lanzamiento': 1997, 'desarrollador': 'Rare', 'valoracion': '9/10'},
                {'titulo': 'Mario Kart 64', 'genero': 'Carreras', 'imagen': 'mariokart.jpg', 'lanzamiento': 1996, 'desarrollador': 'Nintendo EAD', 'valoracion': '9/10'},
                {'titulo': 'Super Smash Bros.', 'genero': 'Lucha', 'imagen': 'smash64.jpg', 'lanzamiento': 1999, 'desarrollador': 'HAL Laboratory', 'valoracion': '8/10'},
            ],
            103: [
                {'titulo': 'Super Smash Bros. Melee', 'genero': 'Lucha', 'imagen': 'smashmelee.jpg', 'lanzamiento': 2001, 'desarrollador': 'HAL Laboratory', 'valoracion': '10/10'},
                {'titulo': 'Metroid Prime', 'genero': 'Acción-Aventura', 'imagen': 'metroidprime.jpg', 'lanzamiento': 2002, 'desarrollador': 'Retro Studios', 'valoracion': '10/10'},
                {'titulo': 'The Legend of Zelda: The Wind Waker', 'genero': 'Aventura', 'imagen': 'zeldawind.jpg', 'lanzamiento': 2002, 'desarrollador': 'Nintendo EAD', 'valoracion': '10/10'},
                {'titulo': 'Super Mario Sunshine', 'genero': 'Plataformas', 'imagen': 'mariosunshine.jpg', 'lanzamiento': 2002, 'desarrollador': 'Nintendo EAD', 'valoracion': '9/10'},
                {'titulo': 'Resident Evil 4', 'genero': 'Survival Horror', 'imagen': 'resindet4.jpg', 'lanzamiento': 2005, 'desarrollador': 'Capcom', 'valoracion': '10/10'},
            ],
            104: [
                {'titulo': 'Wii Sports', 'genero': 'Deportes', 'imagen': 'wiisports.jpg', 'lanzamiento': 2006, 'desarrollador': 'Nintendo EAD', 'valoracion': '8/10'},
                {'titulo': 'Super Mario Galaxy', 'genero': 'Plataformas', 'imagen': 'mariogalaxy.jpg', 'lanzamiento': 2007, 'desarrollador': 'Nintendo EAD', 'valoracion': '10/10'},
                {'titulo': 'The Legend of Zelda: Twilight Princess', 'genero': 'Aventura', 'imagen': 'zeldawii.jpg', 'lanzamiento': 2006, 'desarrollador': 'Nintendo EAD', 'valoracion': '10/10'},
                {'titulo': 'Mario Kart Wii', 'genero': 'Carreras', 'imagen': 'kartwii.jpg', 'lanzamiento': 2008, 'desarrollador': 'Nintendo EAD', 'valoracion': '9/10'},
                {'titulo': 'Super Smash Bros. Brawl', 'genero': 'Lucha', 'imagen': 'smashwii.jpg', 'lanzamiento': 2008, 'desarrollador': 'Sora Ltd.', 'valoracion': '9/10'},
            ],
            105: [
                {'titulo': 'The Legend of Zelda: Breath of the Wild', 'genero': 'Aventura', 'imagen': 'zeldabotw.jpg', 'lanzamiento': 2017, 'desarrollador': 'Nintendo EPD', 'valoracion': '10/10'},
                {'titulo': 'Super Mario Odyssey', 'genero': 'Plataformas', 'imagen': 'odyssey.jpg', 'lanzamiento': 2017, 'desarrollador': 'Nintendo EPD', 'valoracion': '10/10'},
                {'titulo': 'Animal Crossing: New Horizons', 'genero': 'Simulación', 'imagen': 'animal.jpg', 'lanzamiento': 2020, 'desarrollador': 'Nintendo EPD', 'valoracion': '9/10'},
                {'titulo': 'Mario Kart 8 Deluxe', 'genero': 'Carreras', 'imagen': 'kart8.jpg', 'lanzamiento': 2017, 'desarrollador': 'Nintendo EPD', 'valoracion': '9/10'},
                {'titulo': 'Super Smash Bros. Ultimate', 'genero': 'Lucha', 'imagen': 'smashultimate.jpg', 'lanzamiento': 2018, 'desarrollador': 'Sora Ltd.', 'valoracion': '10/10'},
            ],
        }

        for consola_codigo, juegos_lista in juegos_data.items():
            consola = Consola.objects.get(codigo=consola_codigo)
            for juego_info in juegos_lista:
                juego, created = Juego.objects.get_or_create(
                    consola=consola,
                    titulo=juego_info['titulo'],
                    defaults=juego_info
                )
                if created:
                    self.stdout.write(f'Juego creado: {juego.titulo} para {consola.nombre}')

        self.stdout.write(self.style.SUCCESS('Base de datos poblada exitosamente'))
