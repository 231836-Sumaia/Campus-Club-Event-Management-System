from django.urls import path
from . import views

urlpatterns = [
    path('', views.club_list, name='club_list'),
    path('create/', views.club_create, name='club_create'),
    path('edit/<int:pk>/', views.club_update, name='club_update'),
    path('delete/<int:pk>/', views.club_delete, name='club_delete'),

# Club Member URLs
path('members/', views.member_list, name='member_list'),
path('members/add/', views.member_create, name='member_create'),
path('members/edit/<int:pk>/', views.member_update, name='member_update'),
path('members/delete/<int:pk>/', views.member_delete, name='member_delete'),

# Announcement URLs
path('announcements/', views.announcement_list, name='announcement_list'),
path('announcements/add/', views.announcement_create, name='announcement_create'),
path('announcements/edit/<int:pk>/', views.announcement_update, name='announcement_update'),
path('announcements/delete/<int:pk>/', views.announcement_delete, name='announcement_delete'),
]