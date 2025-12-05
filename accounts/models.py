from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# Create your models here.
FREQUENCY_CHOICES = (
    ('once', 'One-time'),
    ('daily', 'Daily'),
    ('weekly', 'Weekly'),
    ('monthly', "Monthly"),
)

class Reminder(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    message = models.TextField()
    next_run = models.DateTimeField()
    frequency = models.CharField(max_length=10, choices=FREQUENCY_CHOICES, default='once')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.user})"
    
    def schedule_next(self):
        """Update next_run based on frequency."""
        if self.frequency == 'once':
            self.is_active = False
        elif self.frequency == 'daily':
            self.next_run += timezone.timedelta(days=1)
        elif self.frequency == 'weekly':
            self.next_run += timezone.timedelta(weeks=1)
        elif self.frequency == 'monthly':
            # naive: add 30 days for monthly
            self.next_run += timezone.timedelta(days=30)
        self.save()