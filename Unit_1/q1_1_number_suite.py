# Name: Vansh Prashant Fartade
# Roll Number: RU-25-11576
# Unit: 1
# Question Number: 1.1

def read_int(prompt, minimum=1, maximum=10**9):
    while True:
        try:
            number = int(input(prompt))
            if minimum <= number <= maximum:
                return number
        except ValueError:
            pass
        print(f"Enter an integer between {minimum} and {maximum}.")


def prime_factors(number):
    factors = []
    divisor = 2
    while divisor * divisor <= number:
        while number % divisor == 0:
            factors.append(divisor)
            number //= divisor
        divisor += 1
    if number > 1:
        factors.append(number)
    return factors


def pyramid(rows):
    for row in range(1, rows + 1):
        print("  " * (rows - row), end="")
        for digit in range(1, row + 1):
            print(digit, end=" " if row > 1 else "")
        for digit in range(row - 1, 0, -1):
            print(digit, end=" " if digit > 1 else "")
        print()


def main():
    while True:
        print("\n1. Prime factors and primality    2. Armstrong and palindrome")
        print("3. GCD and LCM                   4. Number pyramid")
        print("5. Future option                 0. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "0":
            break
        elif choice == "1":
            n = read_int("Positive integer: ")
            factors = prime_factors(n)
            print("Prime factors:", " x ".join(map(str, factors)) or "None")
            print("Prime:", len(factors) == 1)
        elif choice == "2":
            digits = str(read_int("Non-negative integer: ", 0))
            total = sum(int(d) ** len(digits) for d in digits)
            print("Armstrong:", total == int(digits))
            print("Palindrome:", digits == digits[::-1])
        elif choice == "3":
            a = read_int("First positive integer: ")
            b = read_int("Second positive integer: ")
            x, y = a, b
            while y:
                x, y = y, x % y
            print("GCD:", x, " LCM:", a * b // x)
        elif choice == "4":
            pyramid(read_int("Rows (1-9): ", 1, 9))
        elif choice == "5":
            print("Reserved for a future option.")
            pass
        else:
            print("Invalid choice. Try again.")
            continue


if __name__ == "__main__":
    main()
