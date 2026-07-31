from django.core.management.base import BaseCommand

from student_portal.models import Course


COURSES = [
    {
        "course_code": "BTECH-CSE",
        "course_name": "B.Tech Computer Science",
        "duration": "4 years",
        "fees": "85000.00",
        "seats": 60,
        "description": "Build strong foundations in software, systems, and modern computing.",
    },
    {
        "course_code": "BTECH-AIML",
        "course_name": "B.Tech Artificial Intelligence",
        "duration": "4 years",
        "fees": "90000.00",
        "seats": 45,
        "description": "Learn machine learning, data science, and intelligent application design.",
    },
    {
        "course_code": "BCA-APP",
        "course_name": "Bachelor of Computer Applications",
        "duration": "3 years",
        "fees": "60000.00",
        "seats": 80,
        "description": "Turn your interest in technology into practical software development skills.",
    },
    {
        "course_code": "BTECH-DS",
        "course_name": "B.Tech Data Science",
        "duration": "4 years",
        "fees": "88000.00",
        "seats": 50,
        "description": "Turn data into decisions through statistics, analytics, and intelligent systems.",
    },
    {
        "course_code": "BTECH-CYBER",
        "course_name": "B.Tech Cyber Security",
        "duration": "4 years",
        "fees": "87000.00",
        "seats": 40,
        "description": "Learn to protect networks, applications, and digital infrastructure from modern threats.",
    },
    {
        "course_code": "BTECH-IT",
        "course_name": "B.Tech Information Technology",
        "duration": "4 years",
        "fees": "82000.00",
        "seats": 60,
        "description": "Build practical skills across software engineering, cloud platforms, and IT operations.",
    },
    {
        "course_code": "BTECH-EC",
        "course_name": "B.Tech Electronics and Communication",
        "duration": "4 years",
        "fees": "80000.00",
        "seats": 55,
        "description": "Explore embedded systems, communication networks, electronics, and connected devices.",
    },
    {
        "course_code": "BBA-DIGITAL",
        "course_name": "BBA Digital Business",
        "duration": "3 years",
        "fees": "55000.00",
        "seats": 70,
        "description": "Combine business fundamentals with digital strategy, innovation, and entrepreneurship.",
    },
    {
        "course_code": "BCA-CLOUD",
        "course_name": "BCA Cloud Computing",
        "duration": "3 years",
        "fees": "65000.00",
        "seats": 60,
        "description": "Develop applications and infrastructure skills for the cloud-first technology industry.",
    },
    {
        "course_code": "BSC-COMPUTING",
        "course_name": "B.Sc Computer Science",
        "duration": "3 years",
        "fees": "52000.00",
        "seats": 75,
        "description": "Study computing theory and practical programming through a focused science degree.",
    },
    {
        "course_code": "MCA-ADV",
        "course_name": "Master of Computer Applications",
        "duration": "2 years",
        "fees": "72000.00",
        "seats": 45,
        "description": "Advance your software engineering career with postgraduate computing specialisations.",
    },
]


class Command(BaseCommand):
    help = "Create or update the portal's starter courses."

    def handle(self, *args, **options):
        for course_data in COURSES:
            course, created = Course.objects.update_or_create(
                course_code=course_data["course_code"],
                defaults=course_data,
            )
            action = "Created" if created else "Updated"
            self.stdout.write(self.style.SUCCESS(f"{action}: {course.course_name}"))
