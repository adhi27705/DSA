#3. basic calculator(leetcode-772)
# Basic Calculator
def calculate(exp):
  # Evaluate the expression
    return eval(exp)
# Driver code
exp = input("Enter expression: ")
print("Answer:", calculate(exp))
