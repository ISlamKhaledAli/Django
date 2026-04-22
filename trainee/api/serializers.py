from rest_framework import serializers
from ..models import Trainee
from course.models import Course


class TraineeSerializer(serializers.ModelSerializer):
    """
    ModelSerializer for the Trainee model.
    
    Converts Trainee model instances to/from JSON representation.
    Includes all model fields with appropriate field types.
    """
    # Display course name instead of just ID
    course = serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.all(),
        required=False,
        allow_null=True
    )
    
    # Read-only field to display course details
    course_name = serializers.CharField(
        source='course.name',
        read_only=True
    )
    
    class Meta:
        model = Trainee
        fields = [
            'id',
            'name',
            'email',
            'age',
            'course',
            'course_name',
        ]
        read_only_fields = ['id', 'course_name']
        extra_kwargs = {
            'name': {'required': True},
            'email': {'required': True},
            'age': {'required': True},
        }
    
    def validate_age(self, value):
        """
        Validate that age is greater than 18.
        """
        if value is not None and value <= 18:
            raise serializers.ValidationError(
                "Age must be greater than 18."
            )
        return value
    
    def validate_email(self, value):
        """
        Validate that email is unique (excluding current instance on update).
        """
        instance = self.instance
        # If updating, exclude current instance from uniqueness check
        if instance:
            if Trainee.objects.exclude(pk=instance.pk).filter(email=value).exists():
                raise serializers.ValidationError(
                    "A trainee with this email already exists."
                )
        else:
            if Trainee.objects.filter(email=value).exists():
                raise serializers.ValidationError(
                    "A trainee with this email already exists."
                )
        return value
