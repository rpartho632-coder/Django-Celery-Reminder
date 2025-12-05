from celery import shared_task
from django.utils import timezone
from django.core.mail import send_mail
from .models import Reminder
from django.conf import settings

@shared_task
def send_reminder_email(reminder_id):
    try:
        r = Reminder.objects.get(pk=reminder_id)
    except Reminder.DoesNotExist:
        return
    
    subject = f"Reminder: {r.title}"
    message = r.message
    recipient = r.user.email

    if not recipient:
        return
    
    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [recipient],
        fail_silently=False,
    )

@shared_task
def check_and_send_reminders():
    """Run frequently (e.g. every minute). Find due reminders and send email."""
    now = timezone.now()
    due = Reminder.objects.filter(is_active=True, next_run_lte=now)
    for r in due:
        # send email async
        send_reminder_email.delay(r.id)
        # update next_run based on frequency
        r.schedule_next()