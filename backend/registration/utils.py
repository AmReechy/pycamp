import logging

import requests
from django.conf import settings

logger = logging.getLogger(__name__)

BREVO_API_URL = "https://api.brevo.com/v3/smtp/email"


def _send_via_brevo(subject, text_content, to_email, to_name=""):
    if not settings.BREVO_API_KEY:
        logger.warning("BREVO_API_KEY not configured - skipping email send")
        return False

    payload = {
        "sender": {
            "name": settings.EMAIL_SENDER_NAME,
            "email": settings.EMAIL_SENDER_ADDRESS,
        },
        "to": [{"email": to_email, "name": to_name or to_email}],
        "subject": subject,
        "textContent": text_content,
    }
    headers = {
        "accept": "application/json",
        "api-key": settings.BREVO_API_KEY,
        "content-type": "application/json",
    }

    try:
        response = requests.post(BREVO_API_URL, json=payload, headers=headers, timeout=10)
        response.raise_for_status()
        return True
    except requests.RequestException:
        logger.exception("Failed to send email via Brevo API to %s", to_email)
        return False


def send_registration_confirmation(registration):
    if not registration.student_email:
        return
    _send_via_brevo(
        subject="You successfully registered for Python Training on TeachMePython! \U0001F389",
        text_content=(
            f"Hi {registration.first_name},\n\n"
            "Thanks for registering on TeachMePython for the summer Python Programming Training!\n"
            "We'll reach out on the parent/guardian phone number you "
            "provided with payment details, Google Meet link for joining classes"
            "and other important information.\n\n"
            "See you in class!\nThe TeachMePython Team"
        ),
        to_email=registration.student_email,
        to_name=f"{registration.first_name} {registration.last_name}",
    )


def notify_admin_of_new_registration(registration, admin_email='teachmepython26@gmail.com'):
    if not admin_email:
        return
    _send_via_brevo(
        subject=f"New PyCamp registration: {registration.first_name} {registration.last_name}",
        text_content=(
            f"{registration.first_name} {registration.last_name} "
            f"(class {registration.current_class}, age {registration.age}, state {registration.state_of_origin}) just registered.\n"
            f"Parent phone: {registration.parent_phone_number}"
        ),
        to_email=admin_email,
    )


def test_email(to_email="tutorpython0001@gamil.com"):
    """Quick manual test from the Django shell."""
    return _send_via_brevo(
        subject="Brevo API Test",
        text_content="If you got this, the Brevo REST API path is working.",
        to_email=to_email,
    )