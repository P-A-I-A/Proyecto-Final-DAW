from django.core.management.base import BaseCommand
from django.core.mail import send_mail, get_connection
from django.conf import settings


class Command(BaseCommand):
    help = 'Prueba el envío de un correo electrónico real usando SSL (465) o TLS (587)'

    def add_arguments(self, parser):
        parser.add_argument(
            'destinatario',
            nargs='?',
            default='sansmortadela0@gmail.com',
            help='Correo al que se enviará la prueba'
        )

    def handle(self, *args, **options):
        destinatario = options['destinatario']
        self.stdout.write('='*50)
        self.stdout.write(f'Remitente: {settings.EMAIL_HOST_USER}')
        self.stdout.write(f'Destinatario: {destinatario}')
        self.stdout.write('='*50)

        # Puerto 465 (SSL)
        self.stdout.write('1. Intentando por Puerto 465 con SSL (recomendado)...')
        try:
            conexion_ssl = get_connection(
                backend=settings.EMAIL_BACKEND,
                host=settings.EMAIL_HOST,
                port=465,
                username=settings.EMAIL_HOST_USER,
                password=settings.EMAIL_HOST_PASSWORD,
                use_ssl=True,
                use_tls=False,
                timeout=10,
            )
            send_mail(
                'Prueba Fix Mante (Puerto 465 SSL)',
                '¡Hola! Si lees esto, el puerto 465 con SSL funciona perfecto en tu conexión.',
                settings.DEFAULT_FROM_EMAIL,
                [destinatario],
                connection=conexion_ssl,
                fail_silently=False,
            )
            self.stdout.write(self.style.SUCCESS(f'✔ ¡ÉXITO! Correo enviado por el Puerto 465 a {destinatario}'))
            return
        except Exception as e:
            self.stdout.write(self.style.WARNING(f'✖ Falló puerto 465: {e}'))

        # Puerto 587 (TLS)
        self.stdout.write('\n2. Intentando por Puerto 587 con TLS...')
        try:
            conexion_tls = get_connection(
                backend=settings.EMAIL_BACKEND,
                host=settings.EMAIL_HOST,
                port=587,
                username=settings.EMAIL_HOST_USER,
                password=settings.EMAIL_HOST_PASSWORD,
                use_ssl=False,
                use_tls=True,
                timeout=10,
            )
            send_mail(
                'Prueba Fix Mante (Puerto 587 TLS)',
                '¡Hola! Si lees esto, el puerto 587 con TLS funciona en tu conexión.',
                settings.DEFAULT_FROM_EMAIL,
                [destinatario],
                connection=conexion_tls,
                fail_silently=False,
            )
            self.stdout.write(self.style.SUCCESS(f'✔ ¡ÉXITO! Correo enviado por el Puerto 587 a {destinatario}'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'✖ Falló también puerto 587: {e}'))
