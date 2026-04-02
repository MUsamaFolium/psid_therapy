from django.contrib import admin
from .models import Journal, PsidScore

@admin.register(Journal)
class JournalAdmin(admin.ModelAdmin):
  list_display = (
    'patient',
    'input_journal_text',
    'week_no',
    'created_at',
    'updated_at'
  )

  search_fields = (
    'patient',
    'input_journal_text',
    'week_no'
  )

  ordering = ('-created_at',)
  readonly_fields = ('created_at', 'updated_at')


@admin.register(PsidScore)
class PsidScoreAdmin(admin.ModelAdmin):
  list_display = (
    'patient',
    'journal',
    'score',
    'week_no_latest',
    'severity',
    'trend',
    'action',
    'created_at',
    'updated_at'
  )

  search_fields = (
    'patient',
    'journal',
    'score',
    'week_no_latest',
    'severity',
    'trend',
    'action'
  )

  ordering = ('-created_at',)
  readonly_fields = ('created_at', 'updated_at')
