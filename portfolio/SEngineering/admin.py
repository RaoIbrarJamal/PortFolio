
from django.contrib import admin
from .models import SubField, Project, ProjectImage

class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'subfield')
    list_filter = ('subfield',)
    search_fields = ('title', 'description')
    inlines = [ProjectImageInline]
@admin.register(SubField)
class SubFieldAdmin(admin.ModelAdmin):
    list_display = ('name',)
@admin.register(ProjectImage)
class ProjectImageAdmin(admin.ModelAdmin):
    list_display = ('project', 'image')
