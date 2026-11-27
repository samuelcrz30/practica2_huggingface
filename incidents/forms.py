from django import forms
from .models import Incident


class IncidentForm(forms.ModelForm):
    LANGUAGE_CHOICES = [
        ("es", "Spanish (ES)"),
        ("en", "English (EN)"),
        ("fr", "French (FR)"),
        ("de", "German (DE)"),
    ]

    # Extra field not stored in the Incident table
    language = forms.ChoiceField(choices=LANGUAGE_CHOICES, initial="es")

    class Meta:
        model = Incident
        fields = ["room", "image", "audio", "applied_threshold"]
        widgets = {
            "room": forms.TextInput(attrs={"placeholder": "e.g. Room 204, Lobby, Pool"}),
            "image": forms.ClearableFileInput(attrs={"accept": "image/*"}),
            "audio": forms.ClearableFileInput(attrs={"accept": "audio/*"}),
            "applied_threshold": forms.NumberInput(
                attrs={
                    "type": "range",
                    "min": "0.1",
                    "max": "0.9",
                    "step": "0.05",
                    "oninput": "document.getElementById('threshold_val').value = this.value",
                }
            ),
        }