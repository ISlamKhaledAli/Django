from django.urls import path
from . import views

urlpatterns = [
    path('', views.trainee_list, name='trainee_list'),
    path('<int:pk>/', views.trainee_detail, name='trainee_detail'),
    path('add/', views.TraineeCreate.as_view(), name='trainee_add'),
    path('<int:pk>/edit/', views.TraineeUpdate.as_view(), name='trainee_update'),
    path('<int:pk>/delete/', views.TraineeDelete.as_view(), name='trainee_delete'),
]
