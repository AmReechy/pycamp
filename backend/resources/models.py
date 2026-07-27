from django.db import models


class Resource(models.Model):
    class ResourceType(models.TextChoices):
        VIDEO = "VIDEO", "YouTube Video"
        RECORDING = "RECORDING", "Class Recording (Google Meet)"
        IMAGE = "IMAGE", "Image"
        NOTE = "NOTE", "Note / Document"
        LINK = "LINK", "Other Link"

    # Title is optional, per the brief - a resource can be added with just a
    # type + url/file and no title.
    title = models.CharField(max_length=150, blank=True, null=True)
    resource_type = models.CharField(max_length=10, choices=ResourceType.choices)
    description = models.TextField(blank=True, null=True)

    # Used for VIDEO (YouTube link), RECORDING (Google Meet recording link)
    # and LINK (any other external resource).
    url = models.URLField(blank=True, null=True, help_text="Used for YouTube, Google Meet recording, or other links.")

    # Used for IMAGE and NOTE (pdf, docx, pptx, txt, etc.)
    file = models.FileField(upload_to="resources/%Y/%m/", blank=True, null=True)

    week_label = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        help_text="Optional, e.g. 'Week 1' - lets you group resources on the page.",
    )
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        label = self.title or f"{self.get_resource_type_display()} #{self.pk}"
        return label

    def display_title(self):
        return self.title or self.get_resource_type_display()
