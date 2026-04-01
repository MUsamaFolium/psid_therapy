from django.contrib import admin
from .models import PatientProfile, TherapistProfile

@admin.register(PatientProfile)
class PatientProfileAdmin(admin.ModelAdmin):
  list_display = (
      'first_name',
      'last_name',
      'email_address',
      'phone_number',
      'gender',
      'therapist',
      'created_at'
  )

  search_fields = (
      'first_name',
      'last_name',
      'email',
      'phone_number'
  )

  search_fields = (
      'first_name',
      'last_name',
      'email',
      'phone_number'
  )
  ordering = ('-created_at',)
  readonly_fields = ('created_at', 'updated_at')


@admin.register(TherapistProfile)
class TherapistProfileAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'first_name',
        'last_name',
        'email_address',
        'specialization',
        'license_number',
        'phone_number',
    )

    search_fields = (
        'first_name',
        'last_name',
        'email',
        'license_number',
        'specialization',
    )

    list_filter = (
        'specialization',
    )

    ordering = ('-created_at',)

    readonly_fields = ('created_at', 'updated_at')
