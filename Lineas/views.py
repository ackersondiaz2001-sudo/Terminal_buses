from django.shortcuts import render, redirect
from Terminal_buses.forms import *
from django.http import HttpResponse
from django.contrib import messages
from Lineas.models import * 
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.contrib.auth.forms import UserCreationForm


# Create your views here.

def pasajero(request):
    form = PasajeroForm(request.POST or None)
    if form.is_valid():
        form.save()
    return render(request,'pasajero.html',{'form':form})

def bus(request):
    form = BusForm(request.POST or None)
    if form.is_valid():
        form.save()
    return render(request,'bus.html',{'form':form})

def viaje(request):
    form = ViajeForm(request.POST or None)
    if form.is_valid():
        data = form.cleaned_data
        viaje_existe = Viaje.objects.filter(bus=data['bus'],fecha=data['fecha'],salida=data['salida']).first()
        if viaje_existe:
            messages.error(request,'Ya existe un viaje registrado en ese horario con el bus elegido')
            return redirect('viaje')
        else:
            messages.success(request,'registro exitoso, buen viaje')

            form.save()
            return redirect('viaje')
    return render(request,'viaje.html',{'form':form})

def ruta(request):
    form = RutaForm(request.POST or None)
    if form.is_valid():
        form.save()
    return render(request,'ruta.html',{'form':form})

def boleto(request,):
    form = Boleto.objects.all()
    return render(request,'boleto.html',{'boletos':form})
    
def comprar_boleto(request):
    form = BoletoForm(request.POST or None)
    if form.is_valid():
        boleto = form.save()
        return redirect('comprar_boleto')
    
    return render(request, 'comprar_boleto.html', {'form': form})
    

def Inicio(request):
    return render(request, 'Inicio.html')

def cerrar_sesion(request):
    logout(request)
    return redirect('login')

def registro_usuario(request):
    form = UserCreationForm(request.POST)
    
    if form.is_valid():
        form.save()
        return redirect('login')
    
    return render(request, 'registro_usuarios.html',{'form':form})
