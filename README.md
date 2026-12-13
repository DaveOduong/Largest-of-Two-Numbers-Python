# Largest of Two Numbers (Python)

A simple Python command-line program that compares two numbers and returns the larger one.

## How It Works

1. Prompts the user to enter two numbers.
2. Removes leading and trailing whitespace using `strip()`.
3. Converts both inputs to floating-point numbers using `float()`.
4. Compares the numbers using the `>=` operator.
5. Returns the larger number. If both are equal, returns either value.
6. Handles invalid input using `try-except`.

## Usage

Run the script:

```bash
python max_of_two.py
```

## Example Outputs

```text
Enter first number: 15
Enter second number: 8
Largest of (15.0, 8.0): 15.0
```

```text
Enter first number: -5
Enter second number: -2
Largest of (-5.0, -2.0): -2.0
```

```text
Enter first number: 7
Enter second number: 7
Largest of (7.0, 7.0): 7.0
```

```text
Enter first number: abc
Invalid number.
```

## Technical Details

- **Language:** Python 3
- **Function:** `max_of_two(a, b)`
- **Data type:** `float`
- **Comparison:** Uses the `>=` operator.
- **Conditional expression:** Uses a one-line if-else expression.
- **Input validation:** Uses `try-except` to handle invalid input.
- **Return type:** Float.
- **Time complexity:** O(1)
- **Space complexity:** O(1)
