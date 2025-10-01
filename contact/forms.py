from django import forms  # módulo de formularios

class ContactForm(forms.Form):
    # Campo de texto para el nombre (máx 100 caracteres)
    name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control'}))
    # Campo de email con validación automática
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control'}))
    # Área de texto grande para el mensaje
    message = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5}))