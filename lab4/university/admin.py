
from django.contrib import admin
from .models import Faculty, Subject, Student


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description')


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description')


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'email', 'faculty')
    list_filter = ('faculty',)
    search_fields = ('first_name', 'last_name', 'email')
    filter_horizontal = ('subjects',)
