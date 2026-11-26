from django.urls import path

from . import views

app_name = 'incidents'

urlpatterns = [
    path('', views.incident_list, name='incident-list'),
]