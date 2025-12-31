
# Create your views here.
from django.shortcuts import render, redirect
from doctors.models import Doctor
from .models import Appointment
from .models import MedicalRecord

# A1 – Select Specialty
def select_specialty(request):
    return render(request, 'appointments/specialty.html')

# A2 – Choose Doctor
def choose_doctor(request, spec):
    doctors = Doctor.objects.filter(
    specialization__iexact=spec,
    is_available=True
)
    return render(request, 'appointments/doctors.html', {
        'doctors': doctors,
        'spec': spec
    })

# A3 to A6 – Book Appointment
def book_appointment(request, doctor_id, spec):
    patient_id = request.session.get('patient_id')

    if not patient_id:
        return redirect('/users/login/')

    if request.method == 'POST':
        Appointment.objects.create(
            patient_id=patient_id,
            doctor_id=doctor_id,
            specialization=spec,
            appointment_time=request.POST['time'],
            symptoms=request.POST['symptoms'],
            document=request.FILES.get('document')
        )
        return redirect('/users/dashboard/')

    return render(request, 'appointments/book.html', {'doctor_id': doctor_id, 'spec': spec})


def add_record(request, appointment_id):
    if request.method == 'POST':
        MedicalRecord.objects.create(
            patient_id=request.POST['patient_id'],
            doctor_id=request.POST['doctor_id'],
            appointment_id=appointment_id,
            diagnosis=request.POST['diagnosis'],
            prescription=request.POST['prescription'],
            follow_up_date=request.POST['follow_up_date'] or None
        )
        return redirect('/doctors/dashboard/')
    return render(request, 'appointments/add_record.html', {'appointment_id': appointment_id})


def view_records(request):
    patient_id = request.session.get('patient_id')
    records = MedicalRecord.objects.filter(patient_id=patient_id)
    return render(request, 'patient/medical_records.html', {'records': records})
