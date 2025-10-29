from django.shortcuts import render
from .models import *

# Create your views here.

def main(request):
    info = Portfolio.objects.first() # Get the first entry, or use .last() or .get(...)
    skill = Skills.objects.all()
    projects = Project.objects.all().prefetch_related('tags')
    context = {
        'allinfo': info,
        'allskills' : skill,
        'projects': projects,
    }
    
    return render(request, 'index.html', context)

