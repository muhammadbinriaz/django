# tasks/admin.py
from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ["title", "status", "owner", "due_date", "created_at"]
    list_filter = ["status", "created_at"]
    search_fields = ["title", "description"]
    list_editable = ["status"]
    date_hierarchy = "created_at"