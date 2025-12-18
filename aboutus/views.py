from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import TeamMember

def about(request):
    team = TeamMember.objects.filter(is_active=True)
    return render(request, 'about.html', {'team': team})
