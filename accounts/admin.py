from django.contrib import admin
from .models import Reminder

# Register your models here.
class ReminderAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'next_run', 'frequency', 'is_active')
    list_filter = ('frequency', 'is_active')
    search_fields = ('title', 'user__name', "user__email")