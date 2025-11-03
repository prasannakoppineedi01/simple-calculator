print("=== Simple Calculator ===")

expr = input("Enter your expression (e.g. 12+20 or 15/3*2): ")

try:
    allowed_chars = "0123456789+-*/.() "
    if not all(c in allowed_chars for c in expr):
        print("Invalid characters detected! Please use only numbers and + - * /")
    else:
        result = eval(expr)
        print("Result =", result)
except ZeroDivisionError:
    print("Error: Cannot divide by zero")
except Exception as e:
    print("Invalid input! Please check your expression.")
