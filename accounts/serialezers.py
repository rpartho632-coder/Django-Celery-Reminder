from rest_framework import serializers
from .models import *

# class ReminderCreateSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = ["user_id", "title", "message", "next_run", "frequency"]

class ReminderCreateSerializer(serializers.Serializer):
    user_id = serializers.IntegerField()
    title = serializers.CharField(max_length=255)
    message = serializers.CharField()
    next_run = serializers.DateTimeField()
    frequency = serializers.ChoiceField(
        choices=['once', 'daily', 'weekly', 'monthly']
    )