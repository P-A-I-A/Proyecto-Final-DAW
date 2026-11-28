from django.core.management.base import BaseCommand
from core.models import Servicio, ImagenGaleria, ConfiguracionTaller
from tienda.models import Producto


class Command(BaseCommand):
    help = 'Puebla la base de datos con los servicios, productos y fotos iniciales de Fix Mante'

    def handle(self, *args, **options):
        self.stdout.write('Poblando datos de Fix Mante...')

        # Configuración
        config, _ = ConfiguracionTaller.objects.get_or_create(id=1)
        config.nombre = 'Fix Mante'
        config.eslogan = 'Hojalatería y Pintura'
        config.telefono = '831 195 0612'
        config.whatsapp = '528311950612'
        config.email = 'sansmortadela0@gmail.com'
        config.direccion = 'Ciudad Mante, Tamaulipas, México'
        config.latitud = 22.7433
        config.longitud = -98.9747
        config.horario = 'Lunes a Viernes: 8:00 AM – 7:00 PM<br />Sábado: 9:00 AM – 3:00 PM<br />Domingo: cerrado'
        config.mensaje_bienvenida = 'El único taller en Ciudad Mante con horno de pintura profesional. Tecnología y experiencia para restaurar tu vehículo como nuevo.'
        config.save()
        self.stdout.write(self.style.SUCCESS('✔ Configuración del taller guardada.'))

        # Servicios
        servicios_data = [
            {
                'titulo': 'Hojalatería General',
                'precio_desde': 'Desde $1,500',
                'icono': '🔧',
                'destacado': True,
                'orden': 1,
                'descripcion': 'Reparación y reemplazo de láminas, puertas, cofres, cajuelas y cualquier panel de carrocería. Trabajo artesanal con soldadura especializada y formado de paneles a medida.'
            },
            {
                'titulo': 'Pintura con Horno',
                'precio_desde': 'Desde $8,000',
                'icono': '🎨',
                'destacado': True,
                'orden': 2,
                'descripcion': 'Aplicación profesional de pintura automotriz en cabina con horno. Igualación exacta de colores con sistemas computarizados de mezcla. Acabado de calidad agencia.'
            },
            {
                'titulo': 'Enderezado de Carrocería',
                'precio_desde': 'Desde $3,500',
                'icono': '⚙️',
                'destacado': True,
                'orden': 3,
                'descripcion': 'Corrección de daños estructurales con banco de enderezado profesional y mordazas Moclamp. Devolvemos la geometría original del vehículo con precisión milimétrica.'
            },
            {
                'titulo': 'Reparación de Golpes Menores',
                'precio_desde': 'Desde $800',
                'icono': '🚗',
                'destacado': False,
                'orden': 4,
                'descripcion': 'Eliminación de abolladuras y ralladuras pequeñas con técnica Glue Puller, sin necesidad de pintar. Preserva el acabado original de fábrica.'
            },
            {
                'titulo': 'Diagnóstico Electrónico TPMS',
                'precio_desde': 'Desde $450',
                'icono': '🔍',
                'destacado': False,
                'orden': 5,
                'descripcion': 'Escáner especializado para sistemas de presión de neumáticos y otros sensores electrónicos del vehículo. Diagnóstico preciso para reparaciones correctas.'
            },
            {
                'titulo': 'Pulido y Detailing',
                'precio_desde': 'Desde $1,200',
                'icono': '✨',
                'destacado': False,
                'orden': 6,
                'descripcion': 'Pulido a máquina, tratamientos para devolver el brillo a la pintura, aplicación de ceras protectoras y restauración de plásticos exteriores.'
            },
        ]

        for s in servicios_data:
            obj, created = Servicio.objects.update_or_create(
                titulo=s['titulo'],
                defaults=s
            )
        self.stdout.write(self.style.SUCCESS(f'✔ {len(servicios_data)} servicios cargados.'))

        # Galería
        galeria_data = [
            {'titulo': 'Cabina de Pintura', 'categoria': 'cabina', 'destacada': True, 'imagen_url': 'https://fixmante.com.mx/wp-content/uploads/2019/12/DSC09272.jpg'},
            {'titulo': 'Horno de Pintura', 'categoria': 'cabina', 'destacada': True, 'imagen_url': 'https://fixmante.com.mx/wp-content/uploads/2019/12/DSC09273.jpg'},
            {'titulo': 'Cabinas de Pintura', 'categoria': 'cabina', 'destacada': True, 'imagen_url': 'https://fixmante.com.mx/wp-content/uploads/2019/12/DSC09275.jpg'},
            {'titulo': 'Cabina con Horno', 'categoria': 'cabina', 'destacada': True, 'imagen_url': 'https://fixmante.com.mx/wp-content/uploads/2019/12/DSC09277.jpg'},
            {'titulo': 'Cabina con Horno', 'categoria': 'cabina', 'destacada': False, 'imagen_url': 'https://fixmante.com.mx/wp-content/uploads/2019/12/DSC09279.jpg'},
            {'titulo': 'Área de Preparación', 'categoria': 'cabina', 'destacada': False, 'imagen_url': 'https://fixmante.com.mx/wp-content/uploads/2019/12/DSC09282.jpg'},
            {'titulo': 'Equipo Especializado', 'categoria': 'equipo', 'destacada': False, 'imagen_url': 'https://fixmante.com.mx/wp-content/uploads/2019/12/DSC09289.jpg'},
            {'titulo': 'Instalaciones Fix Mante', 'categoria': 'recepcion', 'destacada': False, 'imagen_url': 'https://fixmante.com.mx/wp-content/uploads/2019/12/DSC09291.jpg'},
        ]

        for g in galeria_data:
            ImagenGaleria.objects.update_or_create(
                titulo=g['titulo'],
                imagen_url=g['imagen_url'],
                defaults=g
            )
        self.stdout.write(self.style.SUCCESS(f'✔ {len(galeria_data)} imágenes de galería cargadas.'))

        # Productos
        productos_data = [
            {
                'nombre': 'Cera Carnauba Premium',
                'descripcion': 'Cera de larga duración con protección UV. Ideal para acabados brillantes.',
                'precio': 350.00,
                'stock': 20,
                'activo': True,
                'imagen_externa': 'https://placehold.co/400x400/0d2b45/f5c800/png?text=Cera+Carnauba'
            },
            {
                'nombre': 'Kit Pulidor Profesional',
                'descripcion': 'Set completo con pulidor, abrillantador y bonete de microfibra.',
                'precio': 580.00,
                'stock': 15,
                'activo': True,
                'imagen_externa': 'https://placehold.co/400x400/0d2b45/f5c800/png?text=Kit+Pulidor'
            },
            {
                'nombre': 'Toallas Microfibra (4 pzs)',
                'descripcion': 'Pack de 4 toallas de alta absorción. No rayan la pintura del auto.',
                'precio': 180.00,
                'stock': 30,
                'activo': True,
                'imagen_externa': 'https://placehold.co/400x400/0d2b45/f5c800/png?text=Toallas+Microfibra'
            },
            {
                'nombre': 'Shampoo Automotriz 1L',
                'descripcion': 'Shampoo concentrado pH neutro. Limpia sin dañar la cera ni la pintura.',
                'precio': 120.00,
                'stock': 25,
                'activo': True,
                'imagen_externa': 'https://placehold.co/400x400/0d2b45/f5c800/png?text=Shampoo+Auto'
            },
            {
                'nombre': 'Aromatizante Premium',
                'descripcion': 'Aromatizante de larga duración con fragancia a auto nuevo.',
                'precio': 85.00,
                'stock': 40,
                'activo': True,
                'imagen_externa': 'https://placehold.co/400x400/0d2b45/f5c800/png?text=Aromatizante'
            },
            {
                'nombre': 'Restaurador de Plásticos',
                'descripcion': 'Devuelve el color negro intenso a facias, molduras y plásticos resecados.',
                'precio': 210.00,
                'stock': 18,
                'activo': True,
                'imagen_externa': 'https://placehold.co/400x400/0d2b45/f5c800/png?text=Restaurador+Plasticos'
            },
        ]

        for p in productos_data:
            Producto.objects.update_or_create(
                nombre=p['nombre'],
                defaults=p
            )
        self.stdout.write(self.style.SUCCESS(f'✔ {len(productos_data)} productos cargados en la tienda.'))
        self.stdout.write(self.style.SUCCESS('¡Base de datos de Fix Mante poblada con éxito!'))
