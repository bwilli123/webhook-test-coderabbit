"""
Test file to trigger CodeRabbit review and webhook integration.

This file intentionally has some code quality issues that CodeRabbit should catch.
"""

def calculate_sum(a, b):
    # TODO: Add input validation
    result = a + b
    return result

def process_data(data):
    # This function has unused variables
    temp = []
    items = data.split(',')
    x = 5  # unused variable
    y = 10  # unused variable
    
    for item in items:
        temp.append(item.strip())
    
    return temp

# Missing main guard
if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5]
    total = 0
    for num in numbers:
        total = total + num  # Could use += operator
    
    print("Total is: " + str(total))
    
    test_data = "apple, banana, cherry"
    result = process_data(test_data)
    print(result)
