from django.urls import path
from . import views

app_name = 'trainee'

urlpatterns = [
    # Function-Based Views
    path('', views.trainee_list, name='trainee_list'),
    path('<int:pk>/', views.trainee_detail, name='trainee_detail'),
    path('<int:pk>/delete/', views.trainee_delete, name='trainee_delete'),
    
    # Generic Class-Based View (CreateView)
    path('add/', views.TraineeCreate.as_view(), name='trainee_add'),
    
    # Custom Class-Based View (View)
    path('<int:pk>/edit/', views.TraineeUpdate.as_view(), name='trainee_update'),
]
