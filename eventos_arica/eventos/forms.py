from django import forms
from .models import Eventos
import datetime

class EventosForm(forms.ModelForm):
    class Meta:
        model = Eventos
        fields = ['nombre', 'fecha', 'ubicacion', 'descripcion']
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date'}),
            'descripcion': forms.Textarea(attrs={'rows': 4}),
        }
    def clean_fecha(self):
        fecha = self.cleaned_data.get('fecha')
        if fecha is None:
            raise forms.ValidationError("La fecha es obligatoria.")
        elif fecha < datetime.date.today():
            raise forms.ValidationError("La fecha no puede ser en el pasado.")
        return fecha

class RegistroForm(forms.Form):
    username = forms.CharField(max_length=150, label='Nombre de usuario')
    password1 = forms.CharField(widget=forms.PasswordInput, label='Contraseña')
    password2 = forms.CharField(widget=forms.PasswordInput, label='Confirmar Contraseña')

    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get("password1")
        password2 = cleaned_data.get("password2")

        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Las contraseñas no coinciden.")

        return cleaned_data