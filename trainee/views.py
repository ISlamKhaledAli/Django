from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import CreateView
from django.views import View
from django.contrib import messages
from django.urls import reverse_lazy

from .models import Trainee
from .forms import TraineeForm


# ============================================================================
# FUNCTION-BASED VIEWS
# ============================================================================

def trainee_list(request):
    """
    Display a list of all trainees.
    
    GET /trainee/
    Template: trainee/list.html
    """
    trainees = Trainee.objects.all()
    context = {
        'trainees': trainees,
    }
    return render(request, 'trainee/list.html', context)


def trainee_detail(request, pk):
    """
    Display details of a specific trainee.
    
    GET /trainee/<pk>/
    Template: trainee/trainee_detail.html
    """
    trainee = get_object_or_404(Trainee, pk=pk)
    context = {
        'trainee': trainee,
    }
    return render(request, 'trainee/trainee_detail.html', context)


def trainee_delete(request, pk):
    """
    Delete a trainee with confirmation.
    
    GET /trainee/<pk>/delete/ - Show confirmation page
    POST /trainee/<pk>/delete/ - Delete the trainee
    Template: trainee/delete.html
    """
    trainee = get_object_or_404(Trainee, pk=pk)
    
    if request.method == 'POST':
        trainee_name = trainee.name
        trainee.delete()
        messages.success(
            request,
            f'Trainee "{trainee_name}" has been successfully deleted.'
        )
        return redirect('trainee:trainee_list')
    
    context = {
        'trainee': trainee,
    }
    return render(request, 'trainee/delete.html', context)


# ============================================================================
# GENERIC CLASS-BASED VIEW
# ============================================================================

class TraineeCreate(CreateView):
    """
    Generic CreateView for creating a new trainee.
    
    GET /trainee/add/ - Show creation form
    POST /trainee/add/ - Create a new trainee
    
    Uses Django's built-in CreateView to handle GET and POST requests
    automatically. Redirects to trainee_list on successful creation.
    Template: trainee/form.html
    """
    model = Trainee
    form_class = TraineeForm
    template_name = 'trainee/form.html'
    success_url = reverse_lazy('trainee:trainee_list')
    
    def form_valid(self, form):
        """
        Called when form is valid. Add success message before saving.
        """
        response = super().form_valid(form)
        messages.success(
            self.request,
            f'Trainee "{self.object.name}" has been successfully created.'
        )
        return response


# ============================================================================
# CUSTOM CLASS-BASED VIEW
# ============================================================================

class TraineeUpdate(View):
    """
    Custom class-based view for updating a trainee using django.views.View.
    
    GET /trainee/<pk>/edit/ - Show the update form
    POST /trainee/<pk>/edit/ - Update the trainee
    
    This demonstrates how to create a custom CBV by extending View
    and implementing get() and post() methods. This provides more control
    compared to generic UpdateView.
    Template: trainee/form.html
    """
    
    def get(self, request, pk):
        """
        Handle GET request - Display the update form populated with 
        current trainee data.
        """
        trainee = get_object_or_404(Trainee, pk=pk)
        form = TraineeForm(instance=trainee)
        context = {
            'form': form,
            'trainee': trainee,
        }
        return render(request, 'trainee/form.html', context)
    
    def post(self, request, pk):
        """
        Handle POST request - Process the form submission and update trainee.
        Displays success message and redirects to list view on successful update.
        """
        trainee = get_object_or_404(Trainee, pk=pk)
        form = TraineeForm(request.POST, instance=trainee)
        
        if form.is_valid():
            trainee = form.save()
            messages.success(
                request,
                f'Trainee "{trainee.name}" has been successfully updated.'
            )
            return redirect('trainee:trainee_list')
        
        context = {
            'form': form,
            'trainee': trainee,
        }
        return render(request, 'trainee/form.html', context)
