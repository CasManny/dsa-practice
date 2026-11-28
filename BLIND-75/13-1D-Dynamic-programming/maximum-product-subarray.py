class Solution:
    def maxProductSubArray(self, nums):
        maxProd = minProd = result = nums[0]

        for num in nums[1:]:
            if num < 0:
                maxProd, minProd = minProd, maxProd

            maxProd = max(num, maxProd * num)
            minProd = min(num, minProd * num)

            result = max(result, maxProd)

        return result

    