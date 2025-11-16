from django.shortcuts import render

# Create your views here.
def multiplicacion_view(request):
    return render(request, 'Multiplicacion/multiplicacion.html') 