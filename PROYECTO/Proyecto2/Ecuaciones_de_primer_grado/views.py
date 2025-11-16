from django.shortcuts import render

# Create your views here.
def ecuaciones_de_primer_grado_view(request):
    return render(request, 'Ecuaciones_de_primer_grado/ecuaciones_de_primer_grado.html') 