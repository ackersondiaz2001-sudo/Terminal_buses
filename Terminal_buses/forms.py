from Lineas.models import *
from django import forms

class PasajeroForm(forms.ModelForm):
    class Meta:
        model = Pasajero
        fields = '__all__'

class BusForm(forms.ModelForm):
    class Meta:
        model = Bus
        fields = '__all__'

class RutaForm(forms.ModelForm):
    class Meta:
        model = Ruta
        fields = '__all__'

class ViajeForm(forms.ModelForm):
    class Meta:
        model = Viaje
        fields = '__all__'
        widgets = {
            'fecha': forms.DateInput(attrs={
                'type':'date'
            }),
            'salida': forms.TimeInput(attrs={
                'type':'time'
            })
        }

class BoletoForm(forms.ModelForm):
    class Meta:
        model = Boleto
        fields = '__all__'
