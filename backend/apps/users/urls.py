from django.urls import path
from .views import PatientRegisterView

urlpatterns = [
  path("register/patient/", PatientRegisterView.as_view(), name="patient-register"),
]
