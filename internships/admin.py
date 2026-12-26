from django.contrib import admin

from .models import InternshipRequest, StudentProfile


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ["student_id", "user", "gpa", "major"]
    search_fields = ["student_id", "major", "user__email"]


@admin.register(InternshipRequest)
class InternshipRequestAdmin(admin.ModelAdmin):
    list_display = ["company_name", "position", "student", "status", "start_date", "end_date"]
    list_filter = ["status"]
    search_fields = ["company_name", "position", "student__student_id"]