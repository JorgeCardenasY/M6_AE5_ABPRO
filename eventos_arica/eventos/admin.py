from django.contrib import admin
from .models import Eventos

class EventosAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'ubicacion', 'fecha')
    search_fields = ('nombre', 'ubicacion')
    list_filter = ('fecha',)

admin.site.register(Eventos, EventosAdmin)

# Register your models here.
