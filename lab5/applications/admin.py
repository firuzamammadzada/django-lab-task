
from django.contrib import admin
from .models import Application

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'first_name',
        'last_name',
        'email',
        'age',
        'created_at',
    )

    search_fields = (
        'first_name',
        'last_name',
        'email',
    )

    list_filter = ('created_at',)