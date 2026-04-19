from django.db import models
from track.models import Track
from course.models import Course

class Trainee(models.Model):
    name = models.CharField(max_length=100)
    track = models.ForeignKey(Track, on_delete=models.CASCADE, null=True, blank=True)
    courses = models.ManyToManyField(Course, blank=True)

    def __str__(self):
        return self.name
