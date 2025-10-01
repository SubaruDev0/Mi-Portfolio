from django.shortcuts import render  # función para renderizar HTML

# Vista que muestra la plantilla home.html
def home(request):
    return render(request, 'home.html')