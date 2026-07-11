#4.median of two shorted arrays(leetcode-4)
def findMedianSortedArrays(nums1, nums2):

    # Merge and sort both arrays
    nums = sorted(nums1 + nums2)

    n = len(nums)

    # If number of elements is odd
    if n % 2 == 1:
        return nums[n // 2]

    # If number of elements is even
    else:
        return (nums[n // 2 - 1] + nums[n // 2]) / 2

nums1 = [1, 2]
nums2 = [3, 4]

print(findMedianSortedArrays(nums1, nums2))