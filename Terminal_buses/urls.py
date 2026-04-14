"""
URL configuration for Terminal_buses project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from Lineas.views import *
from django.contrib.auth.views import LoginView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('pasajero/',pasajero, name='pasajero'),
    path('bus/',bus, name='bus'),
    path('viaje/',viaje, name='viaje'),
    path('ruta/',ruta, name='ruta'),
    path('boleto/',boleto, name='boleto'),
    path('Inicio/',Inicio, name='Inicio'),
    path('comprar_boleto/',comprar_boleto, name='comprar_boleto'),
    path('registro_usuario/',registro_usuario, name='registro_usuario'),
    path('login/', LoginView.as_view(template_name="login.html"),name='login'),
    path('logout',cerrar_sesion,name='logout'),
]
 