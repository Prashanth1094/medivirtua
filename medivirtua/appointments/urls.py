from django.urls import path
from . import views

urlpatterns = [

    # A1 – Select Specialty
    path('specialty/', views.select_specialty, name='select_specialty'),

    # A2 – Choose Doctor (THIS WAS MISSING <spec>)
    path('doctors/<str:spec>/', views.choose_doctor, name='choose_doctor'),

    # A3 to A6 – Book Appointment
    path('book/<int:doctor_id>/<str:spec>/', views.book_appointment, name='book_appointment'),

    # Add Medical Record
    path('add-record/<int:appointment_id>/', views.add_record, name='add_record'),

    # View Medical Records
    path('records/', views.view_records, name='view_records'),
]
