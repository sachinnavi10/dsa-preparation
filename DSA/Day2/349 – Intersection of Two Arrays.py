class Solution(object):
    def intersection(self, nums1, nums2):

        seen = set(nums1)
        result = set()

        for num in nums2:
            if num in seen:
                result.add(num)

        return list(result)

nums1 = [1, 2, 5 ,6]
nums2 = [2, 5, 6, 8]
obj = Solution()
result = obj.intersection(nums1, nums2)
print(result)
