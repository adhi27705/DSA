#1.sliding window max(Leetcode-239)
def maxSlidingWindow(nums, k):

    # Store maximum of each window
    result = []

    for i in range(len(nums) - k + 1):
        result.append(max(nums[i:i+k]))

    return result

# Driver code
nums = list(map(int, input("Enter numbers: ").split()))
k = int(input("Enter window size: "))

print(maxSlidingWindow(nums, k))

