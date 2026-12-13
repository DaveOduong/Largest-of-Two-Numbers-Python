def max_of_two(a, b):
    return a if a >= b else b


if __name__ == "__main__":
    try:
        a = float(input("Enter first number: ").strip())
        b = float(input("Enter second number: ").strip())
        print(f"Largest of ({a}, {b}): {max_of_two(a, b)}")
    except ValueError:
        print("Invalid number.")
