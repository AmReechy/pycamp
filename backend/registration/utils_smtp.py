import logging

from django.conf import settings
from django.core.mail import send_mail

logger = logging.getLogger(__name__)


def send_registration_confirmation(registration):
    """Email the student a confirmation, if they gave us an email address."""
    if not registration.student_email:
        return
    try:
        send_mail(
            subject="You successfully registered for Python Training! \U0001F389",
            message=(
                f"Hi {registration.first_name},\n\n"
                "Thanks for registering on TeachMePython for the summer Python Programming Training!\n"
                "We'll reach out on the parent/guardian phone number you "
                "provided with payment details, Google Meet link for joining classes"
                "and other important information.\n\n"
                "See you in class!\nThe TeachMePython Team"
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[registration.student_email],
            fail_silently=False,
        )
    except Exception:
        # Don't let an email hiccup break the registration API response.
        logger.exception("Failed to send registration confirmation email")


def notify_admin_of_new_registration(registration, admin_email="tutorpython0001@gmail.com"):
    """Optional: ping yourself whenever someone registers."""
    if not admin_email:
        return
    try:
        send_mail(
            subject=f"New TeachMePython registration: {registration.first_name} {registration.last_name}",
            message=(
                f"{registration.first_name} {registration.last_name} "
                f"({registration.current_class}, age {registration.age}, from {registration.state_of_origin} state) just registered.\n"
                f"Parent phone: {registration.parent_phone_number}"
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[admin_email],
            fail_silently=False,
        )
        print("Sent successfully\n"*5)
    except Exception:
        logger.exception("Failed to send admin notification email")
        print("Failed to send admin notification email\n"*5)

def test_email(email):
    send_mail(
    subject='Brevo SMTP Test Connection',
    message='This is a verification email from your Django application.',
    from_email=None,  # Automatically falls back to DEFAULT_FROM_EMAIL
    recipient_list=[email],
    fail_silently=False,
)