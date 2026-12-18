# Name: Vansh Prashant Fartade
# Roll Number: RU-25-11576
# Unit: 2
# Question Number: 2.2

operations = 0


def fibonacci(n, a=0, b=1):
    if n == 0:
        return []
    return [a] + fibonacci(n - 1, b, a + b)


def factorial(n):
    return 1 if n < 2 else n * factorial(n - 1)


def recursive_sum(values, index=0):
    if index == len(values):
        return 0
    return values[index] + recursive_sum(values, index + 1)


def binary_search(values, target, left, right):
    if left > right:
        return -1
    mid = (left + right) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, left, mid - 1)
    return binary_search(values, target, mid + 1, right)


def transform(values, discount=10):
    non_negative = list(filter(lambda x: x >= 0, values))
    evens = list(filter(lambda x: x % 2 == 0, non_negative))
    discounted = list(map(lambda x: round(x * (100 - discount) / 100, 2), evens))
    squares = list(map(lambda x: x ** 2, evens))
    print("Non-negative:", non_negative)
    print("Even:", evens)
    print(f"After {discount}% discount:", discounted)
    print("Squares:", squares)


def main():
    global operations
    while True:
        print("\n1. Fibonacci  2. Factorial  3. Sum  4. Binary search  5. Transform  0. Exit")
        choice = input("Option: ").strip()
        if choice == "0":
            break
        try:
            if choice in ("1", "2"):
                n = int(input("Number of terms: " if choice == "1" else "n: "))
                if not 0 <= n <= 500:
                    raise ValueError("Use 0 to 500 for recursion.")
                print(fibonacci(n) if choice == "1" else factorial(n))
            elif choice in ("3", "4", "5"):
                values = list(map(int, input("Space-separated integers: ").split()))
                if not 1 <= len(values) <= 500:
                    raise ValueError("Enter 1 to 500 numbers.")
                if choice == "3":
                    print("Sum:", recursive_sum(values))
                elif choice == "4":
                    values.sort()
                    print("Sorted list:", values)
                    target = int(input("Find: "))
                    index = binary_search(values, target, 0, len(values) - 1)
                    print("Not found" if index == -1 else f"Sorted index: {index}")
                else:
                    transform(values, discount=10)
            else:
                print("Invalid option.")
                continue
        except (ValueError, OverflowError) as error:
            print("Input error:", error)
        else:
            operations += 1
            print("Operations completed:", operations)


if __name__ == "__main__":
    main()
