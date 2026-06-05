# Test file for our calculator
# This is like a teacher checking if our calculator is correct!

import calculator

def test_add():
    """Tests if addition works"""
    result = calculator.add(2, 3)
    assert result == 5, f"Expected 5 but got {result}"
    print("✅ Addition test passed!")

def test_subtract():
    """Tests if subtraction works"""
    result = calculator.subtract(10, 4)
    assert result == 6, f"Expected 6 but got {result}"
    print("✅ Subtraction test passed!")

def test_multiply():
    """Tests if multiplication works"""
    result = calculator.multiply(6, 7)
    assert result == 42, f"Expected 42 but got {result}"
    print("✅ Multiplication test passed!")

def test_divide():
    """Tests if division works"""
    result = calculator.divide(15, 3)
    assert result == 5, f"Expected 5 but got {result}"
    print("✅ Division test passed!")

def test_divide_by_zero():
    """Tests if dividing by zero is handled correctly"""
    result = calculator.divide(10, 0)
    assert result == "Cannot divide by zero!", f"Expected error message but got {result}"
    print("✅ Divide by zero test passed!")

# Run all the tests
if __name__ == "__main__":
    print("🧪 Starting tests for my calculator...")
    print("-" * 30)
    
    test_add()
    test_subtract()
    test_multiply()
    test_divide()
    test_divide_by_zero()
    
    print("-" * 30)
    print("🎉 ALL TESTS PASSED! Your calculator works perfectly! 🎉")