from django.core.validators import RegexValidator
from django.db import models


class Registration(models.Model):
    class Gender(models.TextChoices):
        MALE = "M", "Male"
        FEMALE = "F", "Female"

    class CurrentClass(models.TextChoices):
        JSS1 = "JSS1", "JSS 1"
        JSS2 = "JSS2", "JSS 2"
        JSS3 = "JSS3", "JSS 3"
        SS1 = "SS1", "SS 1"
        SS2 = "SS2", "SS 2"
        SS3 = "SS3", "SS 3"
        PRIMARY = "PRIMARY", "Primary School"
        OTHER = "OTHER", "Other"

    class Session(models.TextChoices):
        MORNING = "MORNING", "Morning"
        AFTERNOON = "AFTERNOON", "Afternoon"

    class NigerianState(models.TextChoices):
        ABIA = "ABIA", "Abia"
        ADAMAWA = "ADAMAWA", "Adamawa"
        AKWA_IBOM = "AKWA_IBOM", "Akwa Ibom"
        ANAMBRA = "ANAMBRA", "Anambra"
        BAUCHI = "BAUCHI", "Bauchi"
        BAYELSA = "BAYELSA", "Bayelsa"
        BENUE = "BENUE", "Benue"
        BORNO = "BORNO", "Borno"
        CROSS_RIVER = "CROSS_RIVER", "Cross River"
        DELTA = "DELTA", "Delta"
        EBONYI = "EBONYI", "Ebonyi"
        EDO = "EDO", "Edo"
        EKITI = "EKITI", "Ekiti"
        ENUGU = "ENUGU", "Enugu"
        FCT = "FCT", "Federal Capital Territory"
        GOMBE = "GOMBE", "Gombe"
        IMO = "IMO", "Imo"
        JIGAWA = "JIGAWA", "Jigawa"
        KADUNA = "KADUNA", "Kaduna"
        KANO = "KANO", "Kano"
        KATSINA = "KATSINA", "Katsina"
        KEBBI = "KEBBI", "Kebbi"
        KOGI = "KOGI", "Kogi"
        KWARA = "KWARA", "Kwara"
        LAGOS = "LAGOS", "Lagos"
        NASARAWA = "NASARAWA", "Nasarawa"
        NIGER = "NIGER", "Niger"
        OGUN = "OGUN", "Ogun"
        ONDO = "ONDO", "Ondo"
        OSUN = "OSUN", "Osun"
        OYO = "OYO", "Oyo"
        PLATEAU = "PLATEAU", "Plateau"
        RIVERS = "RIVERS", "Rivers"
        SOKOTO = "SOKOTO", "Sokoto"
        TARABA = "TARABA", "Taraba"
        YOBE = "YOBE", "Yobe"
        ZAMFARA = "ZAMFARA", "Zamfara"
        NOT_A_NIGERIAN = "NOT_A_NIGERIQN", "Not a Nigwrian"

    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        CONFIRMED = "CONFIRMED", "Confirmed"
        WAITLISTED = "WAITLISTED", "Waitlisted"

    phone_validator = RegexValidator(
        regex=r"^\+?[0-9]{10,14}$",
        message="Enter a valid phone number, e.g. 08012345678 or +2348012345678.",
    )

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    age = models.PositiveSmallIntegerField()
    gender = models.CharField(max_length=1, choices=Gender.choices)
    current_class = models.CharField(max_length=10, choices=CurrentClass.choices)
    preferred_session = models.CharField(max_length=10, choices=Session.choices, null=True)
    state_of_origin = models.CharField(max_length=30, choices=NigerianState.choices, null=True)
    parent_phone_number = models.CharField(max_length=15, validators=[phone_validator])
    student_email = models.EmailField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.current_class})"
