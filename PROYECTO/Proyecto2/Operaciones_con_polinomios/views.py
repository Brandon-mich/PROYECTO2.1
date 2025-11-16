from django.shortcuts import render

# Create your views here.
def operaciones_con_polinomios_view(request):
    return render(request, 'Operaciones_con_polinomios/operaciones_con_polinomios.html') 