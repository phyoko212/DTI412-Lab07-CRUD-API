from django.db.models import Count, F, Q
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from django.contrib.auth import get_user_model

from .models import Category, Event, Registration
from .serializers import (
    CategorySerializer,
    EventSerializer,
    RegistrationSerializer,
    UserSerializer,
    UserRegistrationSerializer,
)

User = get_user_model()


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()

    def get_serializer_class(self):
        if self.action == "create":
            return UserRegistrationSerializer
        return UserSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class EventViewSet(viewsets.ModelViewSet):
    serializer_class = EventSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["category", "category__slug", "is_active", "price"]
    search_fields = ["title", "description", "category__name"]
    ordering_fields = ["start_at", "price", "title", "max_capacity"]

    def get_queryset(self):
        return Event.objects.select_related("category", "organizer").annotate(
            attendee_count=Count("attendees", distinct=True)
        )

    def perform_create(self, serializer):
        if self.request.user.is_authenticated:
            serializer.save(organizer=self.request.user)
        else:
            serializer.save()

    @action(detail=False, methods=["get"], url_path="active")
    def active_events(self, request):
        events = Event.objects.active_with_details()
        serializer = self.get_serializer(events, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=["get"], url_path="low-price-or-webdev")
    def low_price_or_webdev(self, request):
        events = Event.objects.filter(
            Q(price__lt=50.00) | Q(category__slug="web-dev")
        ).select_related("category", "organizer")
        serializer = self.get_serializer(events, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=["get"], url_path="over-capacity")
    def over_capacity(self, request):
        events = (
            Event.objects.annotate(attendee_count=Count("attendees"))
            .filter(attendee_count__gt=F("max_capacity"))
            .select_related("category", "organizer")
        )
        serializer = self.get_serializer(events, many=True)
        return Response(serializer.data)


class RegistrationViewSet(viewsets.ModelViewSet):
    queryset = Registration.objects.select_related("event", "attendee")
    serializer_class = RegistrationSerializer
