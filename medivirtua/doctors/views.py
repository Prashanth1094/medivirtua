from django.shortcuts import render
from .models import Doctor
from emergency.models import EmergencyAlert
from appointments.models import Appointment

# Create your views here.


def dashboard(request):
    appointments = Appointment.objects.all()
    return render(request, 'doctor/dashboard.html', {
        'appointments': appointments
    })
