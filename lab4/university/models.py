
from django.db import models


class Faculty(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Subject(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    faculty = models.ForeignKey(
        Faculty,
        on_delete=models.CASCADE,
        related_name='students'
    )

    subjects = models.ManyToManyField(
        Subject,
        related_name='students',
        blank=True
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
