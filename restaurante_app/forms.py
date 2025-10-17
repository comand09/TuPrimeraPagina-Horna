from django import forms
from .models import Categoria, Plato, Reserva

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nombre', 'descripcion']

class PlatoForm(forms.ModelForm):
    class Meta:
        model = Plato
        fields = ['categoria', 'nombre', 'precio', 'descripcion', 'disponible']

class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ['nombre_cliente', 'email', 'telefono', 'fecha', 'hora', 'cantidad_personas', 'nota']

class BusquedaPlatoForm(forms.Form):
    q = forms.CharField(
        label='Buscar plato',
        max_length=120,
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'Ej. ceviche, lomo...'})
    )

