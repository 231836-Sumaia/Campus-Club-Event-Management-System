from django.urls import path
from . import views

urlpatterns = [
    path('', views.club_list, name='club_list'),
    path('create/', views.club_create, name='club_create'),
    path('edit/<int:pk>/', views.club_update, name='club_update'),
    path('delete/<int:pk>/', views.club_delete, name='club_delete'),
]
