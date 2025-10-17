from django.shortcuts import render, redirect
from django.db.models import Q
from .models import Plato, Categoria, Reserva
from .forms import CategoriaForm, PlatoForm, ReservaForm, BusquedaPlatoForm

# Página principal
def index(request):
    platos = Plato.objects.select_related('categoria').order_by('nombre')[:12]
    form_busqueda = BusquedaPlatoForm()
    return render(request, 'index.html', {'platos': platos, 'form_busqueda': form_busqueda})


# Crear nueva categoría
def agregar_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = CategoriaForm()
    return render(request, 'agregar.html', {'form': form, 'titulo': 'Agregar Categoría'})


# Crear nuevo plato
def agregar_plato(request):
    if request.method == 'POST':
        form = PlatoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = PlatoForm()
    return render(request, 'agregar.html', {'form': form, 'titulo': 'Agregar Plato'})


# Crear nueva reserva
def agregar_reserva(request):
    if request.method == 'POST':
        form = ReservaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = ReservaForm()
    return render(request, 'agregar.html', {'form': form, 'titulo': 'Crear Reserva'})


# Buscar platos
def buscar_platos(request):
    resultados = []
    form = BusquedaPlatoForm(request.GET or None)
    q = ''
    if form.is_valid():
        q = form.cleaned_data.get('q', '')
        if q:
            resultados = Plato.objects.filter(
                Q(nombre__icontains=q) |
                Q(descripcion__icontains=q) |
                Q(categoria__nombre__icontains=q)
            ).select_related('categoria')
    contexto = {'form': form, 'resultados': resultados, 'q': q}
    return render(request, 'buscar.html', contexto)



