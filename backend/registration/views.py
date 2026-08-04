from rest_framework import generics, permissions

from .models import Registration
from .serializers import RegistrationSerializer
from .utils import send_registration_confirmation, notify_admin_of_new_registration


class RegistrationCreateView(generics.CreateAPIView):
    """
    Public endpoint used by the registration form on the website.
    Anyone can submit a registration; only staff can view the list
    (via the Django admin at /admin/).
    """
    queryset = Registration.objects.all()
    serializer_class = RegistrationSerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        registration = serializer.save()
        send_registration_confirmation(registration)
        notify_admin_of_new_registration(registration)
