from django.contrib import admin
from .models import QuizSubmission


@admin.register(QuizSubmission)
class QuizSubmissionAdmin(admin.ModelAdmin):
    list_display  = ('name', 'phone', 'result_title', 'vibe', 'spice', 'mood', 'submitted_at')
    list_filter   = ('result_key', 'vibe', 'spice', 'mood', 'submitted_at')
    search_fields = ('name', 'phone', 'result_title')
    readonly_fields = ('submitted_at',)
    ordering      = ('-submitted_at',)
    date_hierarchy = 'submitted_at'

    # Show counts per result in changelist
    def get_queryset(self, request):
        return super().get_queryset(request).select_related()
