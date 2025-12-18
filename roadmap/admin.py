from django.contrib import admin

# Register your models here.
from .models import RoadmapItem

@admin.register(RoadmapItem)
class RoadmapItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'position', 'date')
    list_editable = ('position',)
    ordering = ('position',)
