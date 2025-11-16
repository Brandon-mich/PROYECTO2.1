"""
URL configuration for Proyecto2 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from . import views
from Suma import views as suma_views
from Resta import views as resta_views 
from Multiplicacion import views as multiplicacion_views 
from Division import views as division_views 
from Operaciones_con_polinomios import views as operaciones_con_polinomios_views
from Factorizacion import views as factorizacion_views
from Impresion_de_rectas_numericas import views as impresion_de_rectas_numericas_views
from Ecuaciones_de_primer_grado import views as ecuaciones_de_primer_grado_views
from Ecuaciones_de_segundo_grado import views as ecuaciones_de_segundo_grado_views
from Jerarquia_de_operaciones import views as jerarquia_de_operaciones_views
from Calculo_de_areas_figuras_planas import views as calculo_de_areas_figuras_planas_views
from Calculo_de_perimetros_figuras_planas import views as Calculo_de_perimetros_figuras_planas_views

urlpatterns = [
    path("admin/", admin.site.urls),
    path('', views.index, name='index'),
    path('suma/', suma_views< name='suma'),
    path('resta/', resta_views< name='resta'),
    path('multiplicacion/', multiplicacion_views< name='multiplicacion'),
    path('division/', division_views< name='division'),
    path('operaciones_con_polinomios/', operaciones_con_polinomios_views< name='operaciones_con_polinomios'),
    path('factorizacion/', factorizacion_views< name='factorizacion'),
    path('impresion_de_rectas_numericas/', impresion_de_rectas_numericas_views< name='impresion_de_rectas_numericas'),
    path('ecuaciones_de_primer_grado/', ecuaciones_de_primer_grado_views< name='ecuaciones_de_primer_grado'),
    path('ecuaciones_de_segundo_grado/', ecuaciones_de_segundo_grado_views< name='ecuaciones_de_segundo_grado'),
    path('jerarquia_de_operaciones/', jerarquia_de_operaciones_views< name='jerarquia_de_operaciones'),
    path('calculo_de_areas_figuras_planas/', calculo_de_areas_figuras_planas_views< name='calculo_de_areas_figuras_planas'),
    path('calculo_de_perimetros_figuras_planas/', Calculo_de_perimetros_figuras_planas_views< name='calculo_de_perimetros_figuras_planas')
]
