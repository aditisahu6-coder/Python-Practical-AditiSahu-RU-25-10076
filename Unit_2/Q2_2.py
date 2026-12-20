# Name: Aditi Sahu
# Roll Number: RU-25-10076
# Unit: 2
# Question Number: 2.2

operations = 0

# Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Recursive Factorial
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Recursive List Sum
def list_sum(numbers):
    if not numbers:
        return 0
    return numbers[0] + list_sum(numbers[1:])


# Recursive Binary Search
def binary_search(arr, target, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return binary_search(arr, target, low, mid - 1)
    else:
        return binary_search(arr, target, mid + 1, high)


# Default and Keyword Arguments
def calculate(a, b=10):
    global operations
    operations += 1
    return a + b


def display_result(name, result):
    print(name, ":", result)


print("--- Recursive Toolkit ---")

n = int(input("Enter a number: "))

if n >= 0:
    print("Factorial:", factorial(n))
    print("Fibonacci:", [fibonacci(i) for i in range(n)])
else:
    print("Enter a non-negative number.")

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

print("Recursive Sum:", list_sum(numbers))

sorted_numbers = sorted(numbers)
print("Sorted List:", sorted_numbers)

target = int(input("Enter number to search: "))
position = binary_search(
    sorted_numbers, target, 0, len(sorted_numbers) - 1
)

print("Search Position:", position)

print("\n--- Function Arguments ---")
print("Default Argument:", calculate(20))
print("Keyword Argument:", calculate(b=5, a=15))

print("Total Operations:", operations)


print("\n--- Data Transformation Pipeline ---")

values = list(map(int, input("Enter numbers for pipeline: ").split()))

cleaned = list(filter(lambda x: x >= 0, values))
evens = list(filter(lambda x: x % 2 == 0, cleaned))
squared = list(map(lambda x: x ** 2, evens))
discounted = list(map(lambda x: x * 0.9, squared))

print("Original:", values)
print("Cleaned:", cleaned)
print("Even Numbers:", evens)
print("Squared Values:", squared)
print("Discounted Values:", discounted)
