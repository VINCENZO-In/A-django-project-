from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import signupbutton

@admin.register(signupbutton)
class signupbuttonAdmin(admin.ModelAdmin):
    list_display = ('youremail', 'date_subscribed')
    search_fields = ('youremail',)
    ordering = ('-date_subscribed',)
