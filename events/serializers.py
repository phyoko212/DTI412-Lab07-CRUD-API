from django.contrib.auth import get_user_model
from rest_framework import serializers

from .models import Category, Event, Registration

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "email", "first_name", "last_name"]


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ["id", "email", "password", "first_name", "last_name"]

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug"]
        read_only_fields = ["slug"]


class RegistrationSerializer(serializers.ModelSerializer):
    attendee_email = serializers.EmailField(source="attendee.email", read_only=True)

    class Meta:
        model = Registration
        fields = ["id", "event", "attendee", "attendee_email", "registered_at"]
        read_only_fields = ["registered_at"]


class EventSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True)
    organizer_email = serializers.EmailField(source="organizer.email", read_only=True)
    attendee_count = serializers.SerializerMethodField()

    class Meta:
        model = Event
        fields = [
            "id",
            "title",
            "description",
            "category",
            "category_name",
            "organizer",
            "organizer_email",
            "price",
            "max_capacity",
            "attendee_count",
            "start_at",
            "end_at",
            "is_active",
            "created_at",
        ]
        read_only_fields = ["created_at"]

    def get_attendee_count(self, obj):
        if hasattr(obj, "attendee_count"):
            return obj.attendee_count
        return obj.attendees.count()

    def validate(self, attrs):
        start_at = attrs.get("start_at", getattr(self.instance, "start_at", None))
        end_at = attrs.get("end_at", getattr(self.instance, "end_at", None))
        if start_at and end_at and end_at <= start_at:
            raise serializers.ValidationError("End time must be after start time.")
        return attrs
