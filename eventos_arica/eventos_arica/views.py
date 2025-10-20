from django.shortcuts import render , redirect
from .models import Eventos

def index(request):
    eventos = Eventos.objects.all()
    return render(request, 'index.html', {'eventos': eventos})

