from django.db import models


class Journal(models.Model):
  patient = models.ForeignKey('users.PatientProfile', on_delete=models.CASCADE)
  input_journal_text = models.CharField(max_length=255)
  week_no = models.IntegerField()
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)

  def __str__(self):
      return self.input_journal_text

class SeverityChoices(models.TextChoices):
  SEVERE = "severe", "Severe"
  MODERATE = "moderate", "Moderate"
  MILD = "mild", "Mild"


class PsidScore(models.Model):
  patient = models.ForeignKey("users.PatientProfile", on_delete=models.CASCADE)
  journal = models.ForeignKey("Journal", on_delete=models.CASCADE)

  score = models.IntegerField()
  week_no_latest = models.IntegerField()
  severity = models.CharField(
    max_length = 100,
    choices = SeverityChoices.choices,
    blank = True
  )

  trend = models.CharField(max_length=100)
  action = models.CharField(max_length=100)
  
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)

  def __str__(self):
    return self.score
