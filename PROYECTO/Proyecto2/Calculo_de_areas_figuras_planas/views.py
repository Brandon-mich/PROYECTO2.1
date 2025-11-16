from django.shortcuts import render

# Create your views here.
def calculo_de_areas_figuras_planas_view(request):
    return render(request, 'Calculo_de_areas_figuras_planas/calculo_de_areas_figuras_planas.html') 