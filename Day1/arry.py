
class Solution(object):
    def intersection(self, nums1, nums2):

        seen = set(nums1)
        result = set()

        for num in nums2:
            if num in seen:
                result.add(num)

        return list(result)


nums1 = [1, 2, 2, 1]
nums2 = [4, 8, 2, 2]
solution = Solution()
result = solution.intersection(nums1, nums2)
print(result)  # Output: [2]