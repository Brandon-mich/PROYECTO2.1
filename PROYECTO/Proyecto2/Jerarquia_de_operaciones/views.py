from django.shortcuts import render

# Create your views here.
def jerarquia_de_operaciones_view(request):
    return render(request, 'Jerarquia_de_operaciones/jerarquia_de_operaciones.html') 