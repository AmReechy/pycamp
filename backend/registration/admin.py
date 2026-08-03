from django.contrib import admin

from .models import Registration


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = (
        "first_name",
        "last_name",
        "age",
        "gender",
        "current_class",
        "preferred_session",
        "parent_phone_number",
        "status",
        "created_at",
    )
    list_filter = ("current_class", "gender", "status")
    search_fields = ("first_name", "last_name", "parent_phone_number", "student_email")
    list_editable = ("status",)
    ordering = ("-created_at",)
