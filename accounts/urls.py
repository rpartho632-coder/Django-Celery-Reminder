from django.urls import path
from .views import *


urlpatterns = [
    path("create-reminder/", create_and_send_reminder, name="create_and_send_reminder"),
]