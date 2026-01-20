from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    path('tracks/add/', views.track_create, name='track_add'),
    path('tracks/<str:pk>/edit/', views.track_update, name='track_edit'),
    path('tracks/<str:pk>/delete/', views.track_delete, name='track_delete'),
]
