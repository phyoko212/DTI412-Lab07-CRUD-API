from datetime import date, timedelta

from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

from .models import InternshipRequest, StudentProfile


class InternshipRequestAPITestCase(APITestCase):
    def setUp(self):
        user = get_user_model().objects.create_user(
            email="student@example.com",
            password="strong-password",
            first_name="Student",
        )
        self.student = StudentProfile.objects.create(
            user=user,
            student_id="S001",
            gpa="3.50",
            major="Software Engineering",
        )

    def test_create_request_and_validate_dates(self):
        url = "/api/v1/requests/"
        payload = {
            "student": self.student.id,
            "company_name": "TechCorp",
            "position": "Backend Intern",
            "start_date": "2027-01-10",
            "end_date": "2027-01-09",
        }

        invalid_response = self.client.post(url, payload, format="json")
        self.assertEqual(invalid_response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("end_date", invalid_response.data)

        payload["end_date"] = "2027-02-10"
        valid_response = self.client.post(url, payload, format="json")
        self.assertEqual(valid_response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(valid_response.data["status"], "PENDING")

    def test_approve_action(self):
        request = InternshipRequest.objects.create(
            student=self.student,
            company_name="TechCorp",
            position="Backend Intern",
            start_date=date.today(),
            end_date=date.today() + timedelta(days=30),
        )

        response = self.client.post(f"/api/v1/requests/{request.pk}/approve/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        request.refresh_from_db()
        self.assertEqual(request.status, "APPROVED")

    def test_status_filter_and_search(self):
        InternshipRequest.objects.create(
            student=self.student,
            company_name="TechCorp",
            position="Backend Intern",
            start_date=date.today(),
            end_date=date.today() + timedelta(days=30),
            status="APPROVED",
        )

        filtered = self.client.get("/api/v1/requests/?status=APPROVED")
        searched = self.client.get("/api/v1/requests/?search=TechCorp")

        self.assertEqual(filtered.status_code, status.HTTP_200_OK)
        self.assertEqual(searched.status_code, status.HTTP_200_OK)
        self.assertEqual(len(filtered.data), 1)
        self.assertEqual(len(searched.data), 1)
