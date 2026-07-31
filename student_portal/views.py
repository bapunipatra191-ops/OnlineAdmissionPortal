from functools import wraps

from django.contrib import messages
from django.contrib.auth.hashers import check_password
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AdmissionApplicationForm, StudentLoginForm, StudentRegistrationForm
from .models import AdmissionApplication, Course, Student


def student_login_required(view):
    @wraps(view)
    def wrapped_view(request, *args, **kwargs):
        if not request.session.get("student_id"):
            messages.info(request, "Please log in to view your dashboard.")
            return redirect("login")
        return view(request, *args, **kwargs)

    return wrapped_view


# Home Page
def home(request):
    return render(request, "home.html")


# Student Registration
def register(request):
    if request.method == "POST":
        form = StudentRegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful. You can now log in.")
            return redirect("login")
    else:
        form = StudentRegistrationForm()

    return render(request, "register.html", {"form": form})


# Student Login
def login_user(request):
    if request.session.get("student_id"):
        return redirect("dashboard")

    form = StudentLoginForm(request.POST or None)
    if form.is_valid():
        try:
            student = Student.objects.get(email__iexact=form.cleaned_data["email"])
        except Student.DoesNotExist:
            student = None

        if student and check_password(form.cleaned_data["password"], student.password):
            request.session["student_id"] = student.id
            return redirect("dashboard")

        form.add_error(None, "Invalid email or password.")

    return render(request, "login.html", {"form": form})


# Logout
def logout_user(request):
    request.session.flush()
    messages.success(request, "You have been logged out.")
    return redirect("home")


# Dashboard
@student_login_required
def dashboard(request):
    student = get_object_or_404(Student, id=request.session["student_id"])
    return render(
        request,
        "dashboard.html",
        {"student": student, "applications": student.applications.select_related("course")},
    )


# Courses
def courses(request):
    all_courses = Course.objects.all()

    return render(
        request,
        "courses.html",
        {
            "courses": all_courses
        }
    )


@student_login_required
def apply_for_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    student = get_object_or_404(Student, id=request.session["student_id"])

    if AdmissionApplication.objects.filter(student=student, course=course).exists():
        messages.info(request, "You have already applied for this course.")
        return redirect("dashboard")

    if request.method == "POST":
        form = AdmissionApplicationForm(request.POST)
        if form.is_valid():
            AdmissionApplication.objects.create(student=student, course=course)
            messages.success(request, "Your application has been submitted.")
            return redirect("dashboard")
    else:
        form = AdmissionApplicationForm()

    return render(request, "apply.html", {"course": course, "form": form})