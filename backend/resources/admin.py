from django.contrib import admin

from .models import Resource


@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ("display_title", "resource_type", "week_label", "is_published", "created_at")
    list_filter = ("resource_type", "is_published", "week_label")
    search_fields = ("title", "description")
    list_editable = ("is_published",)
    ordering = ("-created_at",)
