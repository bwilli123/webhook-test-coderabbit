"""
Test file to trigger CodeRabbit review.
This file has intentional issues for CodeRabbit to catch.
"""

def calculate_sum(a, b):
    # TODO: Add input validation
    result = a + b
    return result

def process_data(data):
    temp = []
    items = data.split(',')
    x = 5  # unused variable
    y = 10  # unused variable
    
    for item in items:
        temp.append(item.strip())
    
    return temp

if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5]
    total = 0
    for num in numbers:
        total = total + num  # Could use +=
    
    print("Total is: " + str(total))
