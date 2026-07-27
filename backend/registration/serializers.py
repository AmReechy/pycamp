from rest_framework import serializers

from .models import Registration


class RegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Registration
        fields = [
            "id",
            "first_name",
            "last_name",
            "age",
            "gender",
            "current_class",
            "parent_phone_number",
            "student_email",
            "status",
            "created_at",
        ]
        read_only_fields = ["id", "status", "created_at"]

    def validate_age(self, value):
        if value < 8 or value > 22:
            raise serializers.ValidationError("Age must be between 8 and 22 for this coaching program.")
        return value

    def validate_first_name(self, value):
        return value.strip().title()

    def validate_last_name(self, value):
        return value.strip().title()
