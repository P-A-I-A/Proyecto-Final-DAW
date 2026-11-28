from django import forms
from django.core.mail import send_mail
from django.conf import settings


class FormularioContacto(forms.Form):
    nombre = forms.CharField(max_length=100)
    email = forms.EmailField()
    telefono = forms.CharField(max_length=20, required=False)
    vehiculo = forms.CharField(max_length=100, required=False)
    mensaje = forms.CharField(widget=forms.Textarea)

    def enviar_correo(self):
        datos = self.cleaned_data
        nombre = datos['nombre']
        email = datos['email']
        telefono = datos.get('telefono')
        if not telefono:
            telefono = "No proporcionado"
        vehiculo = datos.get('vehiculo')
        if not vehiculo:
            vehiculo = "No proporcionado"
        mensaje = datos['mensaje']

        asunto = f"Nuevo mensaje de contacto - {nombre}"
        cuerpo = (
            f"Nombre: {nombre}\n"
            f"Correo: {email}\n"
            f"Teléfono: {telefono}\n"
            f"Vehículo: {vehiculo}\n\n"
            f"Mensaje:\n{mensaje}"
        )
        # Envío al taller
        send_mail(
            asunto,
            cuerpo,
            settings.DEFAULT_FROM_EMAIL,
            [settings.TALLER_EMAIL],
            fail_silently=False,
        )

        # Confirmación al cliente
        if email:
            try:
                cuerpo_usuario = (
                    f"Hola {nombre},\n\n"
                    "Gracias por contactar a Fix Mante. Hemos recibido tu mensaje y "
                    "un asesor del taller se pondrá en contacto contigo a la brevedad.\n\n"
                    f"Tu consulta:\n\"{mensaje}\"\n\n"
                    f"Teléfono: {settings.TALLER_TELEFONO}\n"
                    f"WhatsApp: +{settings.TALLER_WHATSAPP}\n\n"
                    "Fix Mante — Hojalatería y Pintura"
                )
                send_mail(
                    "Hemos recibido tu mensaje - Fix Mante",
                    cuerpo_usuario,
                    settings.DEFAULT_FROM_EMAIL,
                    [email],
                    fail_silently=True,
                )
            except Exception:
                pass
