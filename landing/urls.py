"""
Script Name : urls
Description : URL configuration for landing page
Author      : @tonybnya
"""

from django.urls import path
from . import views

app_name = "landing"

urlpatterns = [
    path("", views.landing_page, name="home"),
]
