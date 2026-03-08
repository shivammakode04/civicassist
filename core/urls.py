
from django.urls import path
from . import views

urlpatterns = [
    path('', views.citizen_view, name='citizen_dashboard'),
    path('official/', views.official_view, name='official_dashboard'),  # Keep this
]
