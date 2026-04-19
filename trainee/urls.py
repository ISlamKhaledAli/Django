from django.urls import path
from . import views

urlpatterns = [
    path('', views.trainee_list, name='trainee_list_base'),
    path('list/', views.trainee_list, name='trainee_list'),
    path('add/', views.trainee_add, name='trainee_add'),
    path('update/<int:id>/', views.trainee_update, name='trainee_update'),
    path('delete/<int:id>/', views.trainee_delete, name='trainee_delete'),
    path('getbyid/<int:id>/', views.trainee_getbyid, name='trainee_getbyid'),
]
