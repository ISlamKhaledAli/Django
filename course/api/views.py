from rest_framework import generics
from rest_framework.authentication import BasicAuthentication
from ..models import Course
from .serializers import CourseSerializer
from trainee.api.permissions import IsAdminOrReadOnly

class CourseList(generics.ListCreateAPIView):
    """
    API view to list all courses or create a new one.
    List: Anyone
    Create: Admin only
    """
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAdminOrReadOnly]

class CourseDetail(generics.RetrieveUpdateDestroyAPIView):
    """
    API view to retrieve, update or delete a course.
    Retrieve: Anyone
    Update/Delete: Admin only
    """
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAdminOrReadOnly]
