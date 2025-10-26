from django.shortcuts import render
from .models import *

# Create your views here.

def main(request):
    info = Portfolio.objects.first() # Get the first entry, or use .last() or .get(...)
    skill = Skills.objects.all()
    context = {
        'allinfo': info,
        'allskills' : skill
    }
    return render(request, 'index.html', context)


def projects_view(request):
    projects = Project.objects.all()
    
    context = {
        'project': projects
    }
    return render(request, 'projects.html',context)
