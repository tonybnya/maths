"""
Script Name : views
Description : PDF export views for calculations
Author      : @tonybnya
"""

from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Document
from .utils import generate_pdf
from mathematics.models import Calculation


@login_required
def export_pdf(request, calculation_id):
    """Export a calculation as PDF."""
    calculation = get_object_or_404(Calculation, id=calculation_id, user=request.user)

    try:
        pdf_content, filename = generate_pdf(calculation)

        response = HttpResponse(pdf_content, content_type="application/pdf")
        response["Content-Disposition"] = f'attachment; filename="{filename}"'

        # Save document record
        document = Document.objects.create(
            calculation=calculation,
            user=request.user,
            filename=filename,
            pdf_file=None,  # We're not storing the file, just generating on demand
        )

        messages.success(request, "PDF exported successfully!")
        return response

    except Exception as e:
        messages.error(request, f"Error generating PDF: {str(e)}")
        return redirect("mathematics:dashboard")


@login_required
def document_list(request):
    """List all generated documents."""
    documents = Document.objects.filter(user=request.user).select_related("calculation")

    context = {
        "documents": documents,
    }
    return render(request, "documents/document_list.html", context)
