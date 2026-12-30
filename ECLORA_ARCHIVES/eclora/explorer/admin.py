from django.contrib import admin
from .models import SpaceIncident

@admin.register(SpaceIncident)
class IncidentAdmin(admin.ModelAdmin):
    list_display = ("title", "date", "agency", "category")
    search_fields = ("title", "description")
