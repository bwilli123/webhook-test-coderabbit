"""Test file with intentional issues for CodeRabbit."""

def calculate_sum(a, b):
    # TODO: Add validation
    result = a + b
    return result

def process_data(data):
    temp = []
    items = data.split(',')
    x = 5  # unused
    y = 10  # unused
    for item in items:
        temp.append(item.strip())
    return temp

if __name__ == "__main__":
    total = 0
    for num in [1, 2, 3, 4, 5]:
        total = total + num
    print("Total: " + str(total))
