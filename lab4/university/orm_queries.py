
from django.db.models import Count
from .models import Faculty, Subject, Student


# 1. FILTER: IT fakültəsində oxuyan tələbələr
print("\n--- FILTER ---")
students = Student.objects.filter(faculty__name="IT")
for student in students:
    print(student.first_name, student.last_name)


# 2. EXCLUDE: IT fakültəsində oxumayan tələbələr
print("\n--- EXCLUDE ---")
students = Student.objects.exclude(faculty__name="IT")
for student in students:
    print(student.first_name, student.last_name)


# 3. ORDER_BY: Tələbələri ada görə sıralamaq
print("\n--- ORDER_BY ---")
students = Student.objects.order_by("first_name")
for student in students:
    print(student.first_name, student.last_name)


# 4. ANNOTATE: Hər tələbənin fənlərinin sayını hesablamaq
print("\n--- ANNOTATE ---")
students = Student.objects.annotate(
    subject_count=Count("subjects")
)
for student in students:
    print(student.first_name, student.subject_count)


# 5. SELECT_RELATED: Tələbə ilə fakültə məlumatını birlikdə almaq
print("\n--- SELECT_RELATED ---")
students = Student.objects.select_related("faculty")
for student in students:
    print(student.first_name, student.faculty.name)
