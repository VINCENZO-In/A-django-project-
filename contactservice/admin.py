from django.contrib import admin

# Register your models here.
from contactservice.models import contactservice
class contactAdmin(admin.ModelAdmin):
    list_display=("yourname","youremail","subject","message")
admin.site.register(contactservice,contactAdmin)