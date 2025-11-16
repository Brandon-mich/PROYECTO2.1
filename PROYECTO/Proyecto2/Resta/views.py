from django.shortcuts import render

# Create your views here.
def resta_view(request):
    return render(request, 'Resta/resta.html') 