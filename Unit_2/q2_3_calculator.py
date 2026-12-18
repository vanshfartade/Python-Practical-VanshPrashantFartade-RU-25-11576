# Name: Vansh Prashant Fartade
# Roll Number: RU-25-11576
# Unit: 2
# Question Number: 2.3

import math


class NegativeSqrtError(ValueError):
    pass


def number(prompt):
    value = float(input(prompt))
    if not math.isfinite(value):
        raise ValueError("Enter a finite number.")
    return value


def calculate(op, x, y=None):
    if op == "+":
        return x + y
    if op == "-":
        return x - y
    if op == "*":
        return x * y
    if op == "/":
        return x / y
    if op == "^":
        return math.pow(x, y)
    if op == "sqrt":
        if x < 0:
            raise NegativeSqrtError("Square root requires a non-negative number.")
        return math.sqrt(x)
    if op == "log":
        return math.log10(x)
    if op == "ln":
        return math.log(x)
    angle = math.radians(x)
    if op == "sin":
        return math.sin(angle)
    if op == "cos":
        return math.cos(angle)
    if op == "tan":
        if x % 180 == 90:
            raise ValueError("Tangent is undefined at this angle.")
        return math.tan(angle)
    raise ValueError("Unknown operation.")


def main():
    history = []
    while True:
        print("\n+  -  *  /  ^  sqrt  log (base 10)  ln  sin  cos  tan  history  exit")
        op = input("Operation: ").strip().lower()
        if op == "exit":
            break
        if op == "history":
            print("\n".join(history) or "No successful calculations yet.")
            continue
        status = "rejected"
        try:
            if op not in "+ - * / ^ sqrt log ln sin cos tan".split():
                raise ValueError("Choose a listed operation.")
            x = number("Degrees: " if op in ("sin", "cos", "tan") else "x: ")
            y = number("y: ") if op in ("+", "-", "*", "/", "^") else None
            result = calculate(op, x, y)
            if not math.isfinite(result):
                raise OverflowError
        except NegativeSqrtError as error:
            print(error)
        except ZeroDivisionError:
            print("Cannot divide by zero.")
        except OverflowError:
            print("Result is too large.")
        except ValueError as error:
            print("Invalid input:", error)
        else:
            expression = f"{op}({x:g})" if y is None else f"{x:g} {op} {y:g}"
            history.append(f"{expression} = {result:.10g}")
            print(history[-1])
            status = "saved"
        finally:
            print(f"Audit: {status} | Valid calculations: {len(history)}")


if __name__ == "__main__":
    main()
