from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APITestCase

from .models import Category, Event


class EventQueryTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.organizer = User.objects.create_user("organizer@example.com", "password123")
        self.category = Category.objects.create(name="Web Development")
        start_at = timezone.now()
        self.event = Event.objects.create(
            title="Django Conference",
            category=self.category,
            organizer=self.organizer,
            price=40,
            max_capacity=100,
            start_at=start_at,
            end_at=start_at + timedelta(hours=2),
        )

    def test_email_is_the_login_field(self):
        self.assertEqual(get_user_model().USERNAME_FIELD, "email")

    def test_active_with_details_returns_event(self):
        event = Event.objects.active_with_details().get(pk=self.event.pk)
        self.assertEqual(event.category.name, "Web Development")
        self.assertEqual(event.organizer.email, "organizer@example.com")

    def test_low_price_or_webdev_filter(self):
        result = Event.objects.affordable_or_webdev()
        self.assertIn(self.event, result)


class EventApiTests(APITestCase):
    def setUp(self):
        User = get_user_model()
        self.organizer = User.objects.create_user("api@example.com", "password123")
        self.category = Category.objects.create(name="Web Development")
        start_at = timezone.now()
        self.event = Event.objects.create(
            title="API Conference",
            category=self.category,
            organizer=self.organizer,
            price=75,
            max_capacity=20,
            start_at=start_at,
            end_at=start_at + timedelta(hours=2),
        )

    def test_event_list_and_detail(self):
        list_response = self.client.get("/api/events/")
        detail_response = self.client.get(f"/api/events/{self.event.pk}/")
        self.assertEqual(list_response.status_code, 200)
        self.assertEqual(detail_response.status_code, 200)

    def test_create_event(self):
        start_at = timezone.now()
        response = self.client.post(
            "/api/events/",
            {
                "title": "Created Conference",
                "description": "Test event",
                "category": self.category.pk,
                "organizer": self.organizer.pk,
                "price": "45.00",
                "max_capacity": 50,
                "start_at": start_at.isoformat(),
                "end_at": (start_at + timedelta(hours=3)).isoformat(),
                "is_active": True,
            },
            format="json",
        )
        self.assertEqual(response.status_code, 201)

    def test_delete_event(self):
        response = self.client.delete(f"/api/events/{self.event.pk}/")
        self.assertEqual(response.status_code, 204)

    def test_missing_event_returns_404(self):
        response = self.client.get("/api/events/999999/")
        self.assertEqual(response.status_code, 404)
