def is_even(number):
    """Return whether number is even."""
    return number % 2 == 0


def calculate_average(numbers):
    """Return the average of a list of numbers."""
    if not numbers:
        raise ValueError("Cannot calculate the average of an empty list")
    return sum(numbers) / len(numbers)


def divide(dividend, divisor):
    """Return dividend divided by divisor."""
    if divisor == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return dividend / divisor
