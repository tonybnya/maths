"""
Script Name : forms
Description : Forms for mathematical calculations
Author      : @tonybnya
"""

from django import forms
from .models import Calculation


class CalculationForm(forms.ModelForm):
    """Form for creating calculations."""

    class Meta:
        model = Calculation
        fields = ["operation", "operand1", "operand2", "description"]
        widgets = {
            "operation": forms.Select(
                attrs={
                    "class": "w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-gray-900 focus:border-transparent"
                }
            ),
            "operand1": forms.NumberInput(
                attrs={
                    "class": "w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-gray-900 focus:border-transparent",
                    "placeholder": "Enter first operand",
                    "step": "any",
                }
            ),
            "operand2": forms.NumberInput(
                attrs={
                    "class": "w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-gray-900 focus:border-transparent",
                    "placeholder": "Enter second operand (if required)",
                    "step": "any",
                }
            ),
            "description": forms.Textarea(
                attrs={
                    "class": "w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-gray-900 focus:border-transparent",
                    "placeholder": "Add a description (optional)",
                    "rows": 3,
                }
            ),
        }
