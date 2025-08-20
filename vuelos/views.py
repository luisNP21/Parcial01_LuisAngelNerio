from django.shortcuts import render, redirect
from django.db.models import Avg, Q
from django.contrib import messages

from .models import Vuelo


def inicio(request):
    return render(request, 'vuelos/home.html')



def registrar(request):

    TIPOS_PERMITIDOS = ['nacional', 'internacional']
    contexto = {"tipos": TIPOS_PERMITIDOS, "errores": {}}

    if request.method == 'POST':
        nombre = (request.POST.get('nombre') or '').strip()
        tipo = (request.POST.get('tipo') or '').strip()
        precio_str = (request.POST.get('precio') or '').strip()


        errores = {}

        if not nombre:
            errores['nombre'] = 'se requiere nombre'

        if tipo not in TIPOS_PERMITIDOS:
            errores['tipo'] = 'debe ser nacional o internacional'

        try:
            precio = float(precio_str)
            if precio < 0:
                errores['precio'] = 'precio no negativo o cero'
        except ValueError:
            errores['precio'] = 'numero invalido'

        if errores:
            contexto['errores'] = errores
            contexto['valores'] = {'nombre': nombre, 'tipo': tipo, 'precio': precio_str}
            return render(request, 'vuelos/registrar.html', contexto)

   
        Vuelo.objects.create(nombre=nombre, tipo=tipo, precio=precio)
        messages.success(request, 'vuelo registrado')
        return redirect('listar')

  
    return render(request, 'vuelos/registrar.html', contexto)



def listar(request):

    vuelos = Vuelo.objects.all().order_by('precio')
    return render(request, 'vuelos/listar.html', {'vuelos': vuelos})



def estadisticas(request):

    total_nacionales = Vuelo.objects.filter(tipo='Nacional').count()
    total_internacionales = Vuelo.objects.filter(tipo='Internacional').count()

    promedio_nacionales = (
        Vuelo.objects.filter(tipo='Nacional').aggregate(prom=Avg('precio'))['prom'] or 0
    )

    contexto = {
        'total_nacionales': total_nacionales,
        'total_internacionales': total_internacionales,
        'promedio_nacionales': promedio_nacionales,
    }
    return render(request, 'vuelos/estadisticas.html', contexto)
