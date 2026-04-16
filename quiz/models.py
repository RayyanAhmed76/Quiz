from django.db import models


class QuizSubmission(models.Model):
    VIBE_CHOICES = [
        ('netflix',   'Netflix & Chill'),
        ('adventure', 'Adventure Mode'),
        ('family',    'Family Dinner'),
    ]
    SPICE_CHOICES = [
        ('mild',   'Mild & Mellow'),
        ('medium', 'Medium — Just Right'),
        ('hot',    'Desi Hot 🔥'),
    ]
    MOOD_CHOICES = [
        ('rice',  'Rice Heaven'),
        ('bbq',   'BBQ & Grill'),
        ('curry', 'Curry Lover'),
    ]

    name         = models.CharField(max_length=120)
    phone        = models.CharField(max_length=30, db_index=True)
    vibe         = models.CharField(max_length=20, choices=VIBE_CHOICES)
    spice        = models.CharField(max_length=20, choices=SPICE_CHOICES)
    mood         = models.CharField(max_length=20, choices=MOOD_CHOICES)
    result_key   = models.CharField(max_length=40)   # e.g. 'hot-rice'
    result_title = models.CharField(max_length=80)   # e.g. 'Spicy Biryani Royalty'
    submitted_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ['-submitted_at']
        verbose_name        = 'Quiz Submission'
        verbose_name_plural = 'Quiz Submissions'

    def __str__(self):
        return f"{self.name} — {self.result_title} ({self.submitted_at:%Y-%m-%d %H:%M})"
