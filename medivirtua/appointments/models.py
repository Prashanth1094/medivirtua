from django.db import models

# Create your models here.

from django.db import models

class Appointment(models.Model):
    patient_id = models.IntegerField()
    doctor_id = models.IntegerField()
    specialization = models.CharField(max_length=100)
    appointment_time = models.DateTimeField()
    symptoms = models.TextField()
    document = models.FileField(upload_to='documents/', null=True, blank=True)
    status = models.CharField(max_length=30, default='CONFIRMED')

    def __str__(self):
        return self.specialization


class MedicalRecord(models.Model):
    patient_id = models.IntegerField()
    doctor_id = models.IntegerField()
    appointment_id = models.IntegerField()
    diagnosis = models.TextField()
    prescription = models.TextField()
    follow_up_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Record for Patient {self.patient_id}"
