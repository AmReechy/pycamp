from rest_framework import generics, permissions

from .models import Registration
from .serializers import RegistrationSerializer


class RegistrationCreateView(generics.CreateAPIView):
    """
    Public endpoint used by the registration form on the website.
    Anyone can submit a registration; only staff can view the list
    (via the Django admin at /admin/).
    """
    queryset = Registration.objects.all()
    serializer_class = RegistrationSerializer
    permission_classes = [permissions.AllowAny]
