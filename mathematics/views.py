"""
Script Name : views
Description : Mathematical calculation views
Author      : @tonybnya
"""

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Calculation
from .forms import CalculationForm
from .utils import perform_calculation


@login_required
def dashboard(request):
    """Dashboard view showing all calculations."""
    calculations = Calculation.objects.filter(user=request.user)

    # Search functionality
    search_query = request.GET.get("search", "")
    if search_query:
        calculations = calculations.filter(
            Q(operation__icontains=search_query)
            | Q(description__icontains=search_query)
        )

    # Filter by operation
    operation_filter = request.GET.get("operation", "")
    if operation_filter:
        calculations = calculations.filter(operation=operation_filter)

    context = {
        "calculations": calculations,
        "search_query": search_query,
        "operation_filter": operation_filter,
        "operations": Calculation.OPERATION_CHOICES,
    }
    return render(request, "mathematics/dashboard.html", context)


@login_required
def create_calculation(request):
    """Create a new calculation."""
    if request.method == "POST":
        form = CalculationForm(request.POST)
        if form.is_valid():
            calculation = form.save(commit=False)
            calculation.user = request.user
            calculation.result = perform_calculation(
                calculation.operation, calculation.operand1, calculation.operand2
            )
            calculation.save()
            messages.success(request, "Calculation performed successfully!")
            return redirect("mathematics:dashboard")
    else:
        form = CalculationForm()

    return render(request, "mathematics/create_calculation.html", {"form": form})


@login_required
def delete_calculation(request, calculation_id):
    """Delete a calculation."""
    try:
        calculation = Calculation.objects.get(id=calculation_id, user=request.user)
        calculation.delete()
        messages.success(request, "Calculation deleted successfully!")
    except Calculation.DoesNotExist:
        messages.error(request, "Calculation not found!")

    return redirect("mathematics:dashboard")
