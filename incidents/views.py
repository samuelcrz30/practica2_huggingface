from django.shortcuts import render

from .models import Incident


def incident_list(request):
    incidents = Incident.objects.all()
    return render(
        request,
        'incidents/incident/list.html',
        {'incidents': incidents},
    )
