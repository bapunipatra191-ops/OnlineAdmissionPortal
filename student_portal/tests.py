from django.contrib.auth.hashers import check_password, make_password
from django.test import TestCase

from .models import AdmissionApplication, Course, Student


class StudentPortalTests(TestCase):
	def test_registration_hashes_password_and_redirects(self):
		response = self.client.post(
			"/register/",
			{
				"full_name": "Ada Lovelace",
				"email": "ada@example.com",
				"phone": "1234567890",
				"password": "strong-password",
			},
		)

		self.assertRedirects(response, "/login/")
		student = Student.objects.get(email="ada@example.com")
		self.assertTrue(check_password("strong-password", student.password))

	def test_dashboard_requires_login(self):
		response = self.client.get("/dashboard/")
		self.assertRedirects(response, "/login/")

	def test_login_and_logout(self):
		Student.objects.create(
			full_name="Ada Lovelace",
			email="ada@example.com",
			phone="1234567890",
			password=make_password("strong-password"),
		)

		response = self.client.post(
			"/login/",
			{"email": "ada@example.com", "password": "strong-password"},
		)
		self.assertRedirects(response, "/dashboard/")
		self.assertContains(self.client.get("/dashboard/"), "Ada Lovelace")

		self.assertRedirects(self.client.get("/logout/"), "/")
		self.assertRedirects(self.client.get("/dashboard/"), "/login/")

	def test_authenticated_student_can_apply_once(self):
		student = Student.objects.create(
			full_name="Ada Lovelace",
			email="ada@example.com",
			phone="1234567890",
			password=make_password("strong-password"),
		)
		course = Course.objects.create(
			course_name="B.Tech CSE",
			course_code="CSE101",
			duration="4 years",
			fees="50000.00",
			seats=30,
			description="Computer Science and Engineering",
		)
		session = self.client.session
		session["student_id"] = student.id
		session.save()

		response = self.client.post(f"/courses/{course.id}/apply/", follow=True)
		self.assertRedirects(response, "/dashboard/")
		self.assertEqual(AdmissionApplication.objects.count(), 1)
		self.assertContains(response, "B.Tech CSE")

		duplicate = self.client.post(f"/courses/{course.id}/apply/", follow=True)
		self.assertRedirects(duplicate, "/dashboard/")
		self.assertEqual(AdmissionApplication.objects.count(), 1)

	def test_courses_are_rendered_from_database(self):
		Course.objects.create(
			course_name="B.Tech CSE",
			course_code="CSE101",
			duration="4 years",
			fees="50000.00",
			seats=30,
			description="Computer Science and Engineering",
		)

		response = self.client.get("/courses/")
		self.assertEqual(response.status_code, 200)
		self.assertContains(response, "B.Tech CSE")
