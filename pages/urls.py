from django.urls import path
from . import views  # importa la vista home

urlpatterns = [
    path('', views.home, name='home'),  # ruta raíz → función home
]