from rest_framework import status, generics
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.response import Response
from rest_framework.authentication import BasicAuthentication
from django.shortcuts import get_object_or_404
from django.db.models import Q

from ..models import Trainee
from .serializers import TraineeSerializer
from .permissions import IsAdminOrReadOnly


@api_view(['GET', 'POST'])
@authentication_classes([BasicAuthentication])
@permission_classes([IsAdminOrReadOnly])
def trainee_list(request):
    """
    Function-Based View for listing and creating trainees.
    Handles filtering by course and searching by name/email.
    Only admins can create.
    """
    if request.method == 'GET':
        queryset = Trainee.objects.all()
        
        # Filter by course if provided
        course_id = request.query_params.get('course', None)
        if course_id:
            queryset = queryset.filter(course_id=course_id)
        
        # Search by name or email
        search_term = request.query_params.get('search', None)
        if search_term:
            queryset = queryset.filter(
                Q(name__icontains=search_term) | Q(email__icontains=search_term)
            )
        
        queryset = queryset.order_by('-id')
        serializer = TraineeSerializer(queryset, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = TraineeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'status': 'success',
                'message': f'Trainee "{request.data.get("name")}" created successfully.',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@authentication_classes([BasicAuthentication])
@permission_classes([IsAdminOrReadOnly])
def trainee_detail(request, pk):
    """
    Function-Based View for retrieving, updating, and deleting a specific trainee.
    Only admins can update or delete.
    """
    trainee = get_object_or_404(Trainee, pk=pk)

    if request.method == 'GET':
        serializer = TraineeSerializer(trainee)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = TraineeSerializer(trainee, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'status': 'success',
                'message': f'Trainee "{serializer.data.get("name")}" updated successfully.',
                'data': serializer.data
            })
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'PATCH':
        serializer = TraineeSerializer(trainee, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'status': 'success',
                'message': f'Trainee "{serializer.data.get("name")}" updated successfully.',
                'data': serializer.data
            })
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        trainee_name = trainee.name
        trainee.delete()
        return Response({
            'status': 'success',
            'message': f'Trainee "{trainee_name}" deleted successfully.'
        }, status=status.HTTP_204_NO_CONTENT)


class TraineeByCourse(generics.GenericAPIView):
    """
    Generic API View to get all trainees grouped by course.
    """
    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAdminOrReadOnly]
    queryset = Trainee.objects.all()
    serializer_class = TraineeSerializer

    def get(self, request, *args, **kwargs):
        from course.models import Course
        
        courses = Course.objects.all()
        result = {}
        
        for course in courses:
            trainees = Trainee.objects.filter(course=course)
            result[course.name] = TraineeSerializer(
                trainees,
                many=True
            ).data
        
        return Response({
            'status': 'success',
            'data': result
        })
