from django.shortcuts import render , redirect
from .models import Eventos
from .forms import EventosForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required , permission_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import TemplateView, ListView
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages

def index(request):
    eventos = Eventos.objects.all()
    return render(request, 'index.html', {'eventos': eventos})

def registro_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Registro exitoso! Ahora puedes iniciar sesión.')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registro.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            messages.error(request, 'Credenciales inválidas')
            return redirect('login')
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required(login_url='/login/')
@permission_required('eventos.add_eventos', login_url='/login/')
def crear_evento(request):
    if request.method == 'POST':
        form = EventosForm(request.POST)
        if form.is_valid():
            evento = form.save(commit=False)
            evento.autor = request.user
            evento.save()
            return redirect('index')
    else:
        form = EventosForm()
    return render(request, 'crear_evento.html', {'form': form})


@login_required(login_url='/login/')
@permission_required('eventos.change_eventos', login_url='/login/')
def editar_evento(request, evento_id):
    evento = Eventos.objects.get(id=evento_id)
    if request.method == 'POST':
        form = EventosForm(request.POST, instance=evento)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = EventosForm(instance=evento)
    return render(request, 'editar_evento.html', {'form': form})

@login_required(login_url='/login/')
@permission_required('eventos.delete_eventos', login_url='/login/')
def eliminar_evento(request, evento_id):
    evento = Eventos.objects.get(id=evento_id)
    if request.method == 'POST':
        evento.delete()
        return redirect('index')
    return render(request, 'eliminar_evento.html', {'evento': evento})

def lista_eventos(request):
    eventos = Eventos.objects.all()
    return render(request, 'lista_eventos.html', {'eventos': eventos})

@login_required(login_url='/login/')
def registrar_asistencia(request, evento_id):
    evento = Eventos.objects.get(id=evento_id)
    evento.asistentes.add(request.user)
    messages.success(request, f'Te has registrado en el evento "{evento.nombre}".')
    return redirect('index')

@login_required(login_url='/login/')
def cancelar_asistencia(request, evento_id):
    evento = Eventos.objects.get(id=evento_id)
    evento.asistentes.remove(request.user)
    messages.info(request, f'Has cancelado tu asistencia al evento "{evento.nombre}".')
    return redirect('index')


class Lista_Eveventos(ListView):
    model = Eventos
    template_name = "lista_eventos_2.html"

class DashboardView(LoginRequiredMixin, ListView):
    model = Eventos
    template_name = 'lista_eventos_2.html'
#    context_object_name = 'eventos'
#    login_url = '/login/'
    def get_queryset(self):
        return Eventos.objects.filter(autor=self.request.user)

class AdminDashboardView(PermissionRequiredMixin, TemplateView):
    template_name = 'admin_dashboard.html'
    permission_required = 'eventos.view_eventos'
