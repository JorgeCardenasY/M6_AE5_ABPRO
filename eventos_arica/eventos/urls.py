from django.urls import path
from . import views
from .views import index, crear_evento, editar_evento, eliminar_evento, lista_eventos, login_view, logout_view

urlpatterns = [
    path('', views.index, name='index'),
    path('crear/', views.crear_evento, name='crear_evento'),
    path('editar/<int:evento_id>/', views.editar_evento, name='editar_evento'),
    path('eliminar/<int:evento_id>/', views.eliminar_evento, name='eliminar_evento'),
    path('lista/', views.lista_eventos, name='lista_eventos'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.DashboardView.as_view(), name='dashboard'),
    path('admin_dashboard/', views.AdminDashboardView.as_view(), name='admin_dashboard'),
    path('registro/', views.registro_view, name='registro'),
    path('registrar/<int:evento_id>/', views.registrar_asistencia, name='registrar_asistencia'),
    path('cancelar/<int:evento_id>/', views.cancelar_asistencia, name='cancelar_asistencia'),
]
