from django.shortcuts import render

# Create your views here.
def factorizacion_view(request):
    return render(request, 'Factorizacion/factorizacion.html') 