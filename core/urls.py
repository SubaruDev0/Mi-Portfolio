from django.contrib import admin  # panel de administración
from django.urls import path, include  # para rutas y apps

urlpatterns = [
    path('admin/', admin.site.urls),          # /admin/
    path('', include('pages.urls')),          # raíz → app "pages"
    path('contact/', include('contact.urls')), # /contact/ → app "contact"
]