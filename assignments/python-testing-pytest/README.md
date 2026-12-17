# 📘 Assignment: Python Testing with pytest

## 🎯 Objective

Learn to verify Python functions by writing clear pytest tests, including normal cases, edge cases, and expected exceptions.

## 📝 Tasks

### 🛠️ Test Basic Function Behavior

#### Description
Open `starter_code.py` and inspect the functions. Create test functions in `test_assignment.py` that verify expected outputs for normal inputs.

#### Requirements
Completed program should:

- Test `is_even()` with at least one even and one odd number
- Test `calculate_average()` with a list containing several numbers
- Use descriptive test function names
- Run `pytest` and report the test results


### 🛠️ Cover Edge Cases

#### Description
Extend the test file to check boundary values and unusual inputs.

#### Requirements
Completed program should:

- Test `calculate_average()` with an empty list
- Test `is_even()` with zero and negative numbers
- Use `pytest.mark.parametrize` for repeated input and expected-output cases


### 🛠️ Test and Fix Expected Errors

#### Description
Use pytest to verify that invalid input raises the correct exception, then fix any implementation bugs that the tests uncover.

#### Requirements
Completed program should:

- Test that `divide()` raises `ZeroDivisionError` for division by zero
- Test that `divide()` returns the correct result for valid numbers
- Pass all tests in `test_assignment.py`
