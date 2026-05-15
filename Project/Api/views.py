from django.shortcuts import render,get_object_or_404,redirect
from .forms import FormularioProductos
from .models import Productos

# Función con Parámetros
def Inicio(request):
    query= Productos.objects.all().order_by('-Codigo')[:3]
    data={
        'tabla':query
    }
    return render(request,'Base.html',data)

def Agregar(request):
    data={
        'Formulario':FormularioProductos()
    }
    if request.method=='POST':
        query=FormularioProductos(data=request.POST,files=request.FILES)
        if query.is_valid():
            query.save()
            data['mensaje']='Datos Registrados'
        else:
            data['Formulario']=FormularioProductos()
    return render(request,'Pages/Agregar.html',data)

def Modificar(request,codigo):
    query = get_object_or_404(Productos,Codigo=codigo)
    data={
        'Formulario':FormularioProductos(instance=query)
    }
    if request.method=='POST':
        query=FormularioProductos(data=request.POST,files=request.FILES)
        if query.is_valid():
            query.save()
            data['mensaje']='Datos Modificados'
        else:
            data['Formulario']=FormularioProductos()
    return render(request,'Pages/Modificar.html',data)
