"""
Script Name : models
Description : Mathematical calculation models
Author      : @tonybnya
"""

from django.db import models
from django.contrib.auth.models import User


class Calculation(models.Model):
    """Model to store mathematical calculations."""

    OPERATION_CHOICES = [
        ("add", "Addition"),
        ("subtract", "Subtraction"),
        ("multiply", "Multiplication"),
        ("divide", "Division"),
        ("power", "Power"),
        ("sqrt", "Square Root"),
        ("lcm", "LCM (Least Common Multiple)"),
        ("gcd", "GCD (Greatest Common Divisor)"),
        ("prime_factors", "Prime Factors"),
        ("is_prime", "Prime Check"),
        ("factorial", "Factorial"),
        ("fibonacci", "Fibonacci Number"),
        ("fibonacci_sequence", "Fibonacci Sequence"),
    ]

    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="calculations"
    )
    operation = models.CharField(max_length=20, choices=OPERATION_CHOICES)
    operand1 = models.FloatField()
    operand2 = models.FloatField(null=True, blank=True)
    result = models.FloatField()
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"Calculation {self.id} - {self.operation} - {self.result}"
