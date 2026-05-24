from django.shortcuts import render
from datetime import date
from .models import Skill, Project

def home(request):
    context = {
        
        'username': 'Farhan',
        'today': date.today(),
        'skills': Skill.objects.filter(is_featured=True),
        'projects': Project.objects.filter(is_featured=True),
    }
    return render(request, 'home.html', context)

def about(request):
    context = {
        'page_title': 'About This Project',
        'description': 'A Django portfolio project built to demonstrate templating, models, views, and admin.',
        'all_skills': Skill.objects.all(),
    }
    return render(request, 'about.html', context)