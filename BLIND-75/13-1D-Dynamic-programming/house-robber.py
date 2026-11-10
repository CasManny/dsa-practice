from typing import List

class Solution:
    def rob(self, nums: List[int]) -> int:
        # If the list of houses is empty, there is nothing to rob
        if not nums:
            return 0
        
        # If there is only one house, the maximum money is just that house's value
        if len(nums) == 1:
            return nums[0]
        
        # Initialize two variables:
        # prev1 = maximum amount robbed up to the previous house
        # prev2 = maximum amount robbed up to the house before the previous one
        prev1, prev2 = 0, 0
        
        # Iterate through each house's money
        for num in nums:
            # Decide whether to rob this house:
            # - If we rob it, we add its value to prev2 (since we can't rob the immediate previous house)
            # - If we skip it, we just take prev1 (best up to the previous house)
            temp = max(prev1, prev2 + num)
            
            # Update prev2 to be the old prev1 (shift window forward)
            prev2 = prev1
            
            # Update prev1 to the new maximum (temp)
            prev1 = temp
        
        # After processing all houses, prev1 holds the maximum money that can be robbed
        return prev1
