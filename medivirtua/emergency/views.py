from django.shortcuts import render, redirect
from django.contrib import messages
from .models import EmergencyAlert


def trigger(request):
    pid = request.session.get('patient_id')

    if not pid:
        messages.error(request, "You must login to trigger an emergency alert.")
        return redirect('/users/login/')

    if request.method == 'POST':
        EmergencyAlert.objects.create(
            patient_id=pid,
            status='ACTIVE',
            description=request.POST.get('description'),
            location=request.POST.get('location'),
            contact=request.POST.get('contact')
        )
        return render(request, 'emergency/sent.html', {'submitted': True})

    return render(request, 'emergency/sent.html', {'submitted': False})
