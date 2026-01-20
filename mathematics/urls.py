"""
Script Name : urls
Description : URL configuration for mathematics app
Author      : @tonybnya
"""

from django.urls import path
from . import views

app_name = "mathematics"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("create/", views.create_calculation, name="create"),
    path("delete/<int:calculation_id>/", views.delete_calculation, name="delete"),
]
