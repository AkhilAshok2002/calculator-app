# My Simple Calculator
# This is like a magic box that does math!

def add(x, y):
    """Adds two numbers"""
    return x + y

def subtract(x, y):
    """Subtracts two numbers"""
    return x - y

def multiply(x, y):
    """Multiplies two numbers"""
    return x * y

def divide(x, y):
    """Divides two numbers"""
    if y == 0:
        return "Cannot divide by zero!"
    return x / y

# This runs when you start the calculator
if __name__ == "__main__":
    print("🎉 WELCOME TO MY CALCULATOR! 🎉")
    print("I can add, subtract, multiply, and divide!")
    print("Example: 5 + 3 =", add(5, 3))
    print("Example: 10 - 4 =", subtract(10, 4))
    print("Example: 6 * 7 =", multiply(6, 7))
    print("Example: 15 / 3 =", divide(15, 3))
