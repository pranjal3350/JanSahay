from django.contrib import admin
from .models import Scheme
# Register your models here.

@admin.register(Scheme)
class SchemeAdmin(admin.ModelAdmin):
    list_display = ("name", "category")
    list_filter = ("category",)
    search_fields = ("name", "description", "eligibility")
