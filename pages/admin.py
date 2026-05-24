from django.contrib import admin
from .models import Skill, Project

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'proficiency', 'is_featured']
    list_filter = ['category', 'is_featured']
    list_editable = ['proficiency', 'is_featured']
    search_fields = ['name']

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'tech_used', 'date_added', 'is_featured']
    list_filter = ['is_featured']
    list_editable = ['is_featured']
    search_fields = ['title', 'description']