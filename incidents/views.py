from django.shortcuts import redirect, render
from .forms import IncidentForm
from .models import Incident
from .services import process_incident


def incident_list(request):
    if request.method == "POST":
        form = IncidentForm(request.POST, request.FILES)
        if form.is_valid():
            incident = form.save()

            image_path = incident.image.path if incident.image else None
            audio_path = incident.audio.path if incident.audio else None
            language = form.cleaned_data.get("language", "es")
            threshold = form.cleaned_data.get("applied_threshold", 0.45)

            ai_results = process_incident(
                image_path=image_path,
                audio_path=audio_path,
                language=language,
                threshold=threshold,
            )

            incident.image_detection = ai_results["image_detection"]
            incident.audio_transcription = ai_results["audio_transcription"]
            incident.unified_text = ai_results["unified_text"]
            incident.department = ai_results["department"]
            incident.confidence = ai_results["confidence"]
            incident.applied_threshold = threshold
            incident.save()

            return redirect("incident_list")
    else:
        form = IncidentForm()

    incidents = Incident.objects.all().order_by("-created_at")
    return render(
        request,
        "incidents/incident/list.html",
        {"form": form, "incidents": incidents},
    )