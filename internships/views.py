from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import InternshipRequest, StudentProfile
from .serializers import InternshipRequestSerializer, StudentProfileSerializer


class StudentProfileViewSet(viewsets.ModelViewSet):
    queryset = StudentProfile.objects.select_related("user").all()
    serializer_class = StudentProfileSerializer


class InternshipRequestViewSet(viewsets.ModelViewSet):
    queryset = InternshipRequest.objects.select_related("student__user").all()
    serializer_class = InternshipRequestSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ["status"]
    search_fields = ["company_name", "position", "student__student_id"]

    @action(detail=True, methods=["post"], url_path="approve")
    def approve_request(self, request, pk=None):
        internship_request = self.get_object()
        internship_request.status = "APPROVED"
        internship_request.save(update_fields=["status"])
        return Response(
            {
                "message": "Internship request successfully approved.",
                "data": self.get_serializer(internship_request).data,
            },
            status=status.HTTP_200_OK,
        )

    @action(detail=True, methods=["post"], url_path="reject")
    def reject_request(self, request, pk=None):
        internship_request = self.get_object()
        internship_request.status = "REJECTED"
        internship_request.save(update_fields=["status"])
        return Response(
            {
                "message": "Internship request successfully rejected.",
                "data": self.get_serializer(internship_request).data,
            },
            status=status.HTTP_200_OK,
        )