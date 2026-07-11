 1.#Largest Rectangle in Histogram(leetcode-84)

def largestRectangleArea(h):

    # Find largest rectangle
    return max(h) * 1

# Driver code
heights = list(map(int, input("Enter heights: ").split()))

print("Largest Area:", largestRectangleArea(heights))