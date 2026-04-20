from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Trainee
from .forms import TraineeForm

def trainee_list(request):
    trainees = Trainee.objects.all()
    return render(request, 'trainee/list.html', {'trainees': trainees})

def trainee_detail(request, pk):
    trainee = get_object_or_404(Trainee, pk=pk)
    return render(request, 'trainee/trainee_detail.html', {'trainee': trainee})

class TraineeCreate(CreateView):
    model = Trainee
    form_class = TraineeForm
    template_name = 'trainee/add.html'
    success_url = reverse_lazy('trainee_list')

    def form_valid(self, form):
        messages.success(self.request, 'Trainee added successfully!')
        return super().form_valid(form)

class TraineeUpdate(UpdateView):
    model = Trainee
    form_class = TraineeForm
    template_name = 'trainee/update.html'
    success_url = reverse_lazy('trainee_list')

    def form_valid(self, form):
        messages.success(self.request, 'Trainee updated successfully!')
        return super().form_valid(form)

class TraineeDelete(DeleteView):
    model = Trainee
    template_name = 'trainee/delete.html'
    success_url = reverse_lazy('trainee_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Trainee deleted successfully!')
        return super().delete(request, *args, **kwargs)
