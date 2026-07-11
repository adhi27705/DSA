#4. remove k digits(leetcode-402)
def removeKdigits(num, k):

    # Remove first k digits
    ans = num[k:]

    # Return 0 if empty
    return ans if ans else "0"

# Driver code
num = input("Enter number: ")
k = int(input("Enter k: "))

print("Result:", removeKdigits(num, k))
