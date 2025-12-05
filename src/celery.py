import os
from celery import Celery
from django.conf import settings


os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'src.settings')


app = Celery('src')


# Load config from Django settings, using CELERY_ prefix for celery-related settings
app.config_from_object('django.conf:settings', namespace='CELERY')


# autodiscover tasks in installed apps
app.autodiscover_tasks()


# optional: set a default schedule for periodic checks (if not using beat)
from celery.schedules import crontab


app.conf.beat_schedule = {
'check-reminders-every-minute': {
'task': 'reminder_app.tasks.check_and_send_reminders',
'schedule': 60.0, # every 60 seconds
},
}