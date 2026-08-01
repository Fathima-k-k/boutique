from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('view-dress/', views.dress_list, name='dress_list'),
    path('add-dress/', views.add_dress, name='add_dress'),
    path('edit-dress/<int:id>/', views.edit_dress, name='edit_dress'),
    path('delete-dress/<int:id>/', views.delete_dress, name='delete_dress'),
]