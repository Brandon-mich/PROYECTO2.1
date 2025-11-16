from django.shortcuts import render

# Create your views here.
def suma_view(request):
    return render(request, 'Suma/suma.html') 