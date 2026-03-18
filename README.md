# Mini NumPy 🟢

Mini NumPy is a lightweight Python library that mimics some of the core functionalities of NumPy, including array creation, element-wise arithmetic, and basic statistics. It is designed for learning and experimentation, providing a simple yet functional framework for understanding how arrays and operations work internally without the need for full NumPy installation. This project is ideal for students, educators, and developers who want to explore array operations, validation, and error handling in a controlled environment.

---

## Table of Contents

- Features
- Installation
- Usage
- Project Structure
- How It Works
- Streamlit Interactive Playground
- Error Handling
- Conclusion

---

## Features

- Array Creation
  - Supports 1D and 2D arrays using standard Python lists.
  - Predefined array types: zeros, ones, identity matrices (eye).
- Array Operations
  - Element-wise addition, subtraction, multiplication, and exponentiation.
  - Supports both scalar and array operations.
- Statistics
  - Compute mean, variance, and standard deviation on arrays.
- Validation & Error Handling
  - Validates shapes to prevent ragged or inconsistent arrays.
  - Checks that all data are numeric.
  - Raises descriptive custom exceptions for common issues.

---

## Installation

1. Clone the repository from GitHub and navigate into the project folder.
2. Ensure Python 3.10+ is installed.
3. Install dependencies: Pydantic is required for validation.

---

## Usage

Mini NumPy allows users to:

- Create arrays from lists, zeros, ones, and identity matrices.
- Perform arithmetic operations with scalars or arrays.
- Calculate statistics like mean, variance, and standard deviation.
- Automatically validate array data and shapes to prevent errors.
- Handle exceptions for ragged arrays, shape mismatches, and non-numeric data.

This makes it a great educational tool to understand how array-based computations work under the hood.

---

## Project Structure

- core/
  - ndarray.py: ndarray class with operations
- creation/
  - array_creation.py: array, zeros, ones, eye functions
- stats/
  - stats.py: mean, variance, std
- validation/
  - schemas.py: Pydantic schema for validation
- exceptions/
  - errors.py: Custom exceptions
- main.py: Demo & tests
- README.md: Project documentation

---

## How It Works

1. Array Representation:
   - Arrays are stored as flat lists internally, with shape and dimensions tracked separately. This allows flexible operations and easy flattening.
2. Array Validation:
   - Shapes are checked to ensure consistent dimensions.
   - All elements are converted to floats for uniformity.
   - Pydantic schemas enforce validation and raise custom exceptions when invalid input is detected.
3. Arithmetic Operations:
   - Element-wise operations are implemented in the ndarray class. Both arrays and scalars are supported, and shape mismatches trigger exceptions.
4. Statistics:
   - Functions such as mean, variance, and standard deviation operate on the flat internal data of the ndarray to provide quick calculations.

---

## Streamlit Interactive Playground

Mini NumPy includes an interactive Streamlit app that allows you to experiment with array creation, operations, and statistics in a user-friendly web interface.

### Running the Playground

1. Install Streamlit: `pip install streamlit`
2. Run the app: `streamlit run app.py`
3. Open your browser to the provided URL (usually `http://localhost:8501`)

### Features of the Playground

- **Array Creation**: Create arrays from lists, zeros, ones, or identity matrices using an intuitive interface
- **Interactive Operations**: Perform element-wise arithmetic operations on arrays
- **Statistics Calculation**: Compute mean, variance, and standard deviation
- **Real-time Feedback**: See results immediately with proper error handling

This playground is perfect for learning and testing Mini NumPy functionality without writing code.

---

## Error Handling

- InvalidShapeError: Raised for ragged or inconsistent arrays.
- DimensionMismatchError: Raised when performing operations on arrays of incompatible shapes.
- NonNumericDataError: Raised when array data contains non-numeric elements.
- InvalidOperationError: Raised for unsupported operations on arrays.

This makes Mini NumPy robust and safe for experimentation without unexpected crashes.

## Conclusion

Mini NumPy is an educational and lightweight alternative to full NumPy for understanding array operations, validation, and basic statistics. It provides a safe environment for experimentation, encourages learning through code exploration, and is ideal for students and developers who want to grasp the underlying mechanics of array-based computations. The project is modular, well-documented, and easily extensible for future enhancements.
