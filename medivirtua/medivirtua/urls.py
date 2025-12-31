"""
URL configuration for medivirtua project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.shortcuts import render
from django.urls import path,include


def home(request):
    consultations = [
    {"title": "Period doubts or Pregnancy", "subtitle": "Gynaecology", "image": "images/pregnancy.jpg"},
    {"title": "Acne or Skin Issues", "subtitle": "Dermatology", "image": "images/acne.webp"},
    {"title": "Cold, Cough or Fever", "subtitle": "General Physician", "image": "images/fever.jpg"},
    {"title": "Child not feeling well", "subtitle": "Pediatrics", "image": "images/child.jpg"},
    {"title": "Heart-related Problems", "subtitle": "Cardiology", "image": "images/heart.jpg"},
    {"title": "Brain & Nerve Issues", "subtitle": "Neurology", "image": "images/brain.jpg"},
]


    articles = [
        {
            "title": "12 Coronavirus Myths and Facts",
            "category": "Coronavirus",
            "author": "Dr. Diana Borgio",
            "image": "images/corona.jpg",
        },
        {
            "title": "Eating Right to Build Immunity",
            "category": "Vitamins",
            "author": "Dr. Diana Borgio",
            "image": "images/immunity.jpg",
        },
    ]

    return render(request, "home/home.html", {
        "consultations": consultations,
        "articles": articles,
    })


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home,name='home'),
    path('users/', include('users.urls')),
    path('doctors/', include('doctors.urls')),
    path('appointments/', include('appointments.urls')),
    path('emergency/', include('emergency.urls')),

]
