from django.contrib import admin
from .models import *
from .models import Project, Tag


# Register your models here.

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'classes')
    search_fields = ('name',)

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title', 'description')
    list_filter = ('tags',)
    filter_horizontal = ('tags',)
    
admin.site.register(Portfolio)
admin.site.register(Skills)