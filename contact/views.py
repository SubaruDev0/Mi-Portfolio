from django.shortcuts import render, redirect  # renderiza o redirige
from django.core.mail import send_mail         # función para enviar emails
from django.contrib import messages            # mensajes flash ("¡enviado!")
from django.conf import settings               # acceder a settings.py
from .forms import ContactForm                 # importa el formulario

def contact_view(request):
    if request.method == 'POST':  # si se envió el formulario
        form = ContactForm(request.POST)  # carga los datos
        if form.is_valid():               # si los datos son válidos
            # Extrae los datos limpios
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            # Envía el email a TU dirección (EMAIL_HOST_USER)
            send_mail(
                subject=f"Portfolio: mensaje de {name}",
                message=f"Email: {email}\n\nMensaje:\n{message}",
                from_email=settings.DEFAULT_FROM_EMAIL,  # remitente
                recipient_list=[settings.EMAIL_HOST_USER],  # destinatario (tú)
                fail_silently=False,  # si falla, lanza error
            )
            # Muestra mensaje de éxito
            messages.success(request, "¡Gracias! Tu mensaje fue enviado.")
            # Redirige para evitar reenvío al recargar
            return redirect('contact')
    else:
        # Si es GET, muestra formulario vacío
        form = ContactForm()
    # Renderiza la plantilla con el formulario
    return render(request, 'contact.html', {'form': form})