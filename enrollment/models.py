from django.db import models
from students.models  import Student
from courses.models import Course

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="enrollments")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="enrollment")
    date_enrolled = models.DateTimeField(auto_now_add=True)
    semester = models.CharField(max_length=20, choices=[
        ("First", "First Semester"),
        ("Second", "Second Semester"),
    ])

    session = models.CharField(max_length=9)

    class Meta:
        unique_together = ('student', 'course', 'session', 'semester') 
    
    def __str__(self):
        return f"{self.student.user.username} -> {self.course.name} ({self.session}, {self.semester})"
