from typing import List

class Solution:
    def missingNumber(self, nums: List[int]) -> int:

        n = len(nums)

        expected_sum = n * (n + 1) // 2

        actual_sum = sum(nums)

        return expected_sum - actual_sum

class BMSolution:
    def missingNumber(self, nums: List[int]) -> int:

        result = len(nums)

        for i in range(len(nums)):
            result ^= i ^ nums[i]

        return result
