def add(a, b):
              return a + b

def subtract(a, b):
              return a - b

def multiply(a, b):
              return a * b

def divide(a, b):
              if b == 0:
                                return "Error: Division by zero"
                            return a / b

def main():
              print("-" * 30)
    print("Welcome to Simple Calculator")
    print("-" * 30)
    print("Options: +, -, *, /")

    try:
                      op = input("Choose operation (+, -, *, /): ").strip()
                      num1 = float(input("Enter first number: "))
                      num2 = float(input("Enter second number: "))

        if op == '+':
                              result = add(num1, num2)
elif op == '-':
            result = subtract(num1, num2)
elif op == '*':
            result = multiply(num1, num2)
elif op == '/':
            result = divide(num1, num2)
else:
            print("Invalid operation!")
            return

        print(f"\nResult: {num1} {op} {num2} = {result}")
except ValueError:
        print("Invalid input! Please enter numbers.")

if __name__ == "__main__":
              main()
