 #5.maxium sum of 3 non overlapping sub arrays.(leetcode-689)
def maxSumOfThreeSubarrays(nums, k):

    n = len(nums)

    max_sum = 0
    answer = []

    # First subarray starting index
    for i in range(n - 3 * k + 1):

        # Second subarray starting index
        for j in range(i + k, n - 2 * k + 1):

            # Third subarray starting index
            for l in range(j + k, n - k + 1):

                # Sum of first subarray
                sum1 = sum(nums[i:i+k])

                # Sum of second subarray
                sum2 = sum(nums[j:j+k])

                # Sum of third subarray
                sum3 = sum(nums[l:l+k])
                # Total sum
                total = sum1 + sum2 + sum3

                # Update maximum sum
                if total > max_sum:
                    max_sum = total
                    answer = [i, j, l]

    return answer

# Input
nums = [1,2,1,2,6,7,5,1]
k = 2

# Output
print(maxSumOfThreeSubarrays(nums, k))
