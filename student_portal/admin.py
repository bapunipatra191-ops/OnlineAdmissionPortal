from django.contrib import admin
from .models import AdmissionApplication, Course, Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone', 'created_at')
    search_fields = ('full_name', 'email')

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('course_name', 'course_code', 'duration', 'fees', 'seats')
    search_fields = ('course_name', 'course_code')


@admin.register(AdmissionApplication)
class AdmissionApplicationAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'status', 'submitted_at', 'updated_at')
    list_filter = ('status', 'course')
    search_fields = ('student__full_name', 'student__email', 'course__course_name')