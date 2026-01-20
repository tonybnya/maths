"""
Script Name : urls
Description : URL configuration for documents app
Author      : @tonybnya
"""

from django.urls import path
from . import views

app_name = "documents"

urlpatterns = [
    path("export/pdf/<int:calculation_id>/", views.export_pdf, name="export_pdf"),
    path("list/", views.document_list, name="list"),
]
