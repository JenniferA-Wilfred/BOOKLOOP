from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from pathlib import Path

def validate_avatar(image):
    allowed = {".jpg", ".jpeg", ".png", ".webp"}
    extension = Path(image.name).suffix.lower()
    if extension not in allowed:
        raise ValidationError("Only JPG, JPEG, PNG and WEBP images are allowed.")
    if image.size > 2 * 1024 * 1024:
        raise ValidationError("Profile image must be 2 MB or smaller.")

class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile")
    avatar = models.ImageField(upload_to="profiles/", blank=True, null=True, validators=[validate_avatar])

    def __str__(self):
        return f"{self.user.username}'s profile"
