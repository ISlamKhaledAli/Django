from rest_framework import serializers
from ..models import Course

class CourseSerializer(serializers.ModelSerializer):
    """
    ModelSerializer for the Course model.
    """
    class Meta:
        model = Course
        fields = ['id', 'name', 'description']
        read_only_fields = ['id']
