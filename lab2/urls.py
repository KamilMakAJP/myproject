from django.urls import path
from . import views

app_name = 'lab2'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('gallery/', views.gallery, name='gallery'),
    path('gallery/<int:photo_id>/', views.photo_detail, name='photo_detail'),
]