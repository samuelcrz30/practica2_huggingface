from django.db import models


class Incident(models.Model):
    # User inputs
    room = models.CharField(max_length=100)
    image = models.ImageField(upload_to="incidents/images/", blank=True, null=True)
    audio = models.FileField(upload_to="incidents/audios/", blank=True, null=True)

    # Pipeline intermediate outputs
    image_detection = models.TextField(blank=True)
    audio_transcription = models.TextField(blank=True)
    unified_text = models.TextField(blank=True)

    # Final classification & parameters
    department = models.CharField(max_length=100, blank=True)
    confidence = models.FloatField(null=True, blank=True)
    applied_threshold = models.FloatField(default=0.5)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        status = self.department if self.department else "Pending"
        return f"{self.room} - {status} ({self.created_at:%Y-%m-%d %H:%M})"