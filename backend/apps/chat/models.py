from django.db import models

class Chat(models.Model):
  patient = models.ForeignKey('users.PatientProfile', on_delete=models.CASCADE)
  message = models.TextField()
  date = models.DateField()
  time = models.TimeField()
