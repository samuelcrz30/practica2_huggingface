from django.shortcuts import redirect, render
from .forms import IncidentForm
from .models import Incident


def index(request):
    if request.method == "POST":
        form = IncidentForm(request.POST, request.FILES)
        if form.is_valid():
            incident = form.save(commit=False)
            selected_lang = form.cleaned_data["language"]

            incident.image_detection = "[Test] Detected object placeholder"
            incident.audio_transcription = f"[Test - {selected_lang}] Audio transcription placeholder"
            incident.unified_text = "[Test] Unified English text placeholder"
            incident.department = "Maintenance (Test)"
            incident.confidence = 0.85
            incident.save()

            return redirect("incidents:index")
    else:
        form = IncidentForm()

    incidents = Incident.objects.all()
    return render(request, "incidents/incident/list.html", {"form": form, "incidents": incidents})