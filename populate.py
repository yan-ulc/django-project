import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from django.contrib.auth.models import User
from onlinecourse.models import Course, Lesson, Question, Choice

# Create superuser
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin')

# Create a test learner
if not User.objects.filter(username='student1').exists():
    User.objects.create_user('student1', 'student1@example.com', 'password123')

# Create Course
course, created = Course.objects.get_or_create(
    name='Introduction to Cloud Computing',
    description='Learn the basics of cloud computing.',
    total_enrollment=0
)

# Create Lesson
Lesson.objects.get_or_create(
    title='What is Cloud Computing?',
    course=course,
    content='Cloud computing is the on-demand availability of computer system resources.',
    order=0
)

# Create Questions and Choices
q1, created = Question.objects.get_or_create(course=course, content='What does SaaS stand for?', grade=5)
if created:
    Choice.objects.create(question=q1, content='Software as a Service', is_correct=True)
    Choice.objects.create(question=q1, content='Storage as a Service', is_correct=False)
    Choice.objects.create(question=q1, content='System as a Service', is_correct=False)

q2, created = Question.objects.get_or_create(course=course, content='Which of the following is an example of IaaS?', grade=5)
if created:
    Choice.objects.create(question=q2, content='Google Workspace', is_correct=False)
    Choice.objects.create(question=q2, content='AWS EC2', is_correct=True)
    Choice.objects.create(question=q2, content='Salesforce', is_correct=False)

print("Database populated successfully.")
