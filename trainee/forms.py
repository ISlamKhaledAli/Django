from django import forms
from .models import Trainee
from course.models import Course

class TraineeForm(forms.ModelForm):
    course = forms.ModelChoiceField(queryset=Course.objects.all(), required=True)

    class Meta:
        model = Trainee
        fields = ['name', 'email', 'age', 'course']

    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age is None:
            raise forms.ValidationError("Age is required")
        if age <= 18:
            raise forms.ValidationError("Age must be greater than 18")
        return age
