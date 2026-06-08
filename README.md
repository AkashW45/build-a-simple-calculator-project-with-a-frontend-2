# Simple Calculator

A basic calculator GUI built with Python's Tkinter library.

## Features

- Addition, subtraction, multiplication, division
- Decimal point support
- Clear button
- Error handling for invalid expressions and division by zero

## Requirements

- Python 3.6 or later
- Tkinter (included with standard Python distribution)

## Usage

Run the calculator:

```bash
python calculator.py
```

## Testing

Run unit tests:

```bash
python -m unittest tests/test_calculator.py
```

## Project Structure

- `calculator.py` - Main application (GUI and logic in one file)
- `tests/test_calculator.py` - Unit tests for the evaluate function
- `.gitignore` - Python git ignore patterns
- `.github/workflows/ci.yml` - GitHub Actions workflow for running tests
