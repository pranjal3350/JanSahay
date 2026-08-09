from django.contrib import admin
from .models import Scheme
# Register your models here.

@admin.register(Scheme)
class SchemeAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'category',
        'is_active',
        'created_at',
    )

    list_filter = (
        'category',
        'is_active',
    )

    search_fields = (
        'name',
        'description',
    )
