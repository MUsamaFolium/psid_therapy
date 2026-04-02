from django.db import models
from django.contrib.auth.models import User


class GenderChoice(models.TextChoices):
  MALE  = "male", "Male"
  FEMALE = "female", "Female"
  OTHER = "other", "Other"


class PatientProfile(models.Model):
  user = models.OneToOneField(User, on_delete=models.CASCADE)
  therapist = models.ForeignKey(

    'TherapistProfile',
    on_delete = models.SET_NULL,
    null = True,
    blank = True, 
    related_name = 'patients'
  )
  first_name = models.CharField(max_length = 100)
  last_name = models.CharField(max_length = 100)

  email_address = models.EmailField()
  phone_number = models.CharField(max_length = 15)
  address = models.TextField()
  date_of_birth = models.DateField()
  gender = models.CharField(
    max_length = 10,
    choices = GenderChoice.choices,
    blank = True
  )

  profile_picture = models.ImageField(
        upload_to='patients_profiles/',
        null=True,
        blank=True
    )
  
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)

  def __str__(self):
    return f"{self.first_name} {self.last_name}"


class TherapistProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    title = models.CharField(max_length=50)

    specialization = models.CharField(max_length=255)
    license_number = models.CharField(max_length=100)

    email_address = models.EmailField()
    phone_number = models.CharField(max_length=20)

    bio = models.TextField(blank=True)

    profile_picture = models.ImageField(
        upload_to='therapist_profiles/',
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} {self.first_name} {self.last_name}"


class Session(models.Model):
  patient = models.ForeignKey('PatientProfile', on_delete=models.CASCADE)
  date = models.DateField()
  time = models.TimeField()
