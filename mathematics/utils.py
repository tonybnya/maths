"""
Script Name : utils
Description : Utility functions for mathematical calculations
Author      : @tonybnya
"""

import math
from typing import Optional, List


def gcd(a: float, b: float) -> float:
    """Calculate greatest common divisor using Euclidean algorithm."""
    a, b = abs(int(a)), abs(int(b))
    while b:
        a, b = b, a % b
    return a


def lcm(a: float, b: float) -> float:
    """Calculate least common multiple."""
    if a == 0 or b == 0:
        return 0
    return abs(int(a) * int(b)) // gcd(a, b)


def is_prime(n: float) -> float:
    """Check if a number is prime."""
    n = int(n)
    if n < 2:
        return 0  # False
    if n == 2:
        return 1  # True
    if n % 2 == 0:
        return 0  # False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return 0  # False
    return 1  # True


def prime_factors(n: float) -> float:
    """Get prime factors of a number and return as comma-separated string converted to float."""
    n = int(abs(n))
    if n < 2:
        return 0.0

    factors = []

    # Handle 2s
    while n % 2 == 0:
        factors.append(2)
        n = n // 2

    # Handle odd numbers
    i = 3
    while i * i <= n:
        while n % i == 0:
            factors.append(i)
            n = n // i
        i += 2

    if n > 2:
        factors.append(n)

    # Return sum of factors for storage, or first factor if none
    return float(sum(factors) if factors else 0)


def factorial(n: float) -> float:
    """Calculate factorial of a non-negative integer."""
    n = int(n)
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n > 170:  # Prevent overflow
        raise ValueError("Factorial too large (maximum 170)")
    return math.factorial(n)


def fibonacci(n: float) -> float:
    """Get nth Fibonacci number (0-indexed)."""
    n = int(n)
    if n < 0:
        raise ValueError("Fibonacci is not defined for negative numbers")
    if n == 0:
        return 0
    elif n == 1:
        return 1

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fibonacci_sequence(n: float) -> float:
    """Generate Fibonacci sequence up to n terms and return sum for storage."""
    n = int(n)
    if n <= 0:
        return 0.0
    if n == 1:
        return 0.0

    sequence = [0, 1]
    for i in range(2, n):
        sequence.append(sequence[-1] + sequence[-2])

    return float(sum(sequence))


def perform_calculation(
    operation: str, operand1: float, operand2: Optional[float] = None
) -> float:
    """
    Perform mathematical calculation based on operation.

    Args:
        operation: Type of operation ('add', 'subtract', 'multiply', 'divide', 'power', 'sqrt', 'lcm', 'gcd', 'prime_factors', 'is_prime', 'factorial', 'fibonacci', 'fibonacci_sequence')
        operand1: First operand
        operand2: Second operand (optional for some operations)

    Returns:
        Result of the calculation

    Raises:
        ValueError: If operation is invalid or division by zero occurs
    """
    if operation == "add":
        return operand1 + (operand2 or 0)
    elif operation == "subtract":
        return operand1 - (operand2 or 0)
    elif operation == "multiply":
        return operand1 * (operand2 or 1)
    elif operation == "divide":
        if operand2 is None or operand2 == 0:
            raise ValueError("Cannot divide by zero")
        return operand1 / operand2
    elif operation == "power":
        return operand1 ** (operand2 or 2)
    elif operation == "sqrt":
        if operand1 < 0:
            raise ValueError("Cannot calculate square root of negative number")
        return math.sqrt(operand1)
    elif operation == "lcm":
        if operand2 is None:
            raise ValueError("LCM requires two operands")
        return lcm(operand1, operand2)
    elif operation == "gcd":
        if operand2 is None:
            raise ValueError("GCD requires two operands")
        return gcd(operand1, operand2)
    elif operation == "prime_factors":
        return prime_factors(operand1)
    elif operation == "is_prime":
        return is_prime(operand1)
    elif operation == "factorial":
        return factorial(operand1)
    elif operation == "fibonacci":
        return fibonacci(operand1)
    elif operation == "fibonacci_sequence":
        return fibonacci_sequence(operand1)
    else:
        raise ValueError(f"Unknown operation: {operation}")


def format_calculation_display(calculation) -> str:
    """
    Format calculation for display.

    Args:
        calculation: Calculation object

    Returns:
        Formatted string representation
    """
    if calculation.operation == "add":
        return f"{calculation.operand1} + {calculation.operand2 or 0} = {calculation.result}"
    elif calculation.operation == "subtract":
        return f"{calculation.operand1} - {calculation.operand2 or 0} = {calculation.result}"
    elif calculation.operation == "multiply":
        return f"{calculation.operand1} × {calculation.operand2 or 1} = {calculation.result}"
    elif calculation.operation == "divide":
        return f"{calculation.operand1} ÷ {calculation.operand2} = {calculation.result}"
    elif calculation.operation == "power":
        return (
            f"{calculation.operand1}^{calculation.operand2 or 2} = {calculation.result}"
        )
    elif calculation.operation == "sqrt":
        return f"√{calculation.operand1} = {calculation.result}"
    elif calculation.operation == "lcm":
        return f"LCM({calculation.operand1}, {calculation.operand2}) = {calculation.result}"
    elif calculation.operation == "gcd":
        return f"GCD({calculation.operand1}, {calculation.operand2}) = {calculation.result}"
    elif calculation.operation == "prime_factors":
        factors_str = get_prime_factors_string(int(calculation.operand1))
        return f"Prime factors of {calculation.operand1}: {factors_str}"
    elif calculation.operation == "is_prime":
        prime_status = "Prime" if calculation.result == 1 else "Not Prime"
        return f"{calculation.operand1} is {prime_status}"
    elif calculation.operation == "factorial":
        return f"{int(calculation.operand1)}! = {int(calculation.result)}"
    elif calculation.operation == "fibonacci":
        return f"Fibonacci({int(calculation.operand1)}) = {int(calculation.result)}"
    elif calculation.operation == "fibonacci_sequence":
        seq = get_fibonacci_sequence(int(calculation.operand1))
        return f"Fibonacci sequence ({int(calculation.operand1)} terms): {seq}"
    else:
        return f"{calculation.operation}({calculation.operand1}, {calculation.operand2}) = {calculation.result}"


def get_prime_factors_string(n: int) -> str:
    """Get prime factors as a formatted string."""
    if n < 2:
        return "None"

    factors = []

    # Handle 2s
    while n % 2 == 0:
        factors.append(2)
        n = n // 2

    # Handle odd numbers
    i = 3
    while i * i <= n:
        while n % i == 0:
            factors.append(i)
            n = n // i
        i += 2

    if n > 2:
        factors.append(n)

    return " × ".join(map(str, factors))


def get_fibonacci_sequence(n: int) -> str:
    """Get Fibonacci sequence as a formatted string."""
    if n <= 0:
        return "[]"
    elif n == 1:
        return "[0]"
    elif n == 2:
        return "[0, 1]"

    sequence = [0, 1]
    for i in range(2, n):
        sequence.append(sequence[-1] + sequence[-2])

    return str(sequence)
