from django.shortcuts import render

# Create your views here.


from django.shortcuts import render, redirect
from .models import Patient

def register(request):
    if request.method == 'POST':
        Patient.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            password=request.POST['password'],
            age=request.POST['age'],
            gender=request.POST['gender']
        )
        return redirect('/users/login/')
    return render(request, 'auth/register.html')


def login_view(request):
    if request.method == 'POST':
        user = Patient.objects.filter(
            email=request.POST['email'],
            password=request.POST['password']
        ).first()
        if user:
            request.session['patient_id'] = user.id
            return redirect('/users/dashboard/')
    return render(request, 'auth/login.html')


def dashboard(request):
    return render(request, 'patient/dashboard.html')
