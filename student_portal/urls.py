from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),

    # Authentication
    path('register/', views.register, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),

    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),

    # Courses
    path('courses/', views.courses, name='courses'),
    path('courses/<int:course_id>/apply/', views.apply_for_course, name='apply_course'),
]