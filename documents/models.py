"""
Script Name : models
Description : Document models for PDF exports
Author      : @tonybnya
"""

from django.db import models
from django.contrib.auth.models import User


class Document(models.Model):
    """Model to store generated PDF documents."""

    calculation = models.ForeignKey(
        "mathematics.Calculation", on_delete=models.CASCADE, related_name="documents"
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="documents")
    pdf_file = models.FileField(upload_to="documents/pdfs/")
    filename = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"Document {self.id} - {self.filename}"
