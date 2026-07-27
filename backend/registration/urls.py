from django.urls import path

from .views import RegistrationCreateView

urlpatterns = [
    path("register/", RegistrationCreateView.as_view(), name="registration-create"),
]
