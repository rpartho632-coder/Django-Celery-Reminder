from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.contrib.auth.models import User
from django.utils import timezone

from .models import *
from .serialezers import *
from .tasks import *

# Create your views here.
@api_view(["POST"])
def create_and_send_reminder(request):
    serializers = ReminderCreateSerializer(data=request.data)

    if serializers.is_valid():
        user_id = serializers.validated_data.get("user_id")
        title = serializers.validated_data.get("title")
        message = serializers.validated_data.get("message")
        next_run = serializers.validated_data.get("next_run")
        frequency = serializers.validated_data.get("frequency")

        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response(
                {"error": "Invalid user ID."},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Create reminder object
        reminder = Reminder.objects.create(
            user=user,
            title=title,
            message=message,
            next_run=next_run,
            frequency=frequency,
            is_active=True,
        )

        # First email send now (optional)
        send_reminder_email.delay(reminder.id)

        return Response(
            {
                "message": "Reminder created successfully. Email will be sent automatically.",
                "reminder_id": reminder.id
            },
            status=status.HTTP_201_CREATED
        )
    return Response(
        {"errors": serializers.errors},
        status=status.HTTP_400_BAD_REQUEST
    )