class Solution:
    def sumOfTwoIntegers(self, a, b):
        MASK = 0xFFFFFFFF
        MAX = 0x7FFFFFFF

        while b != 0:
            carry = (a & b) << 1 
            a = (a ^ b) & MASK
            b = carry & MASK 

        if a <= MAX:
            return a 

        return ~(a ^ MASK)

sol = Solution()

print(sol.sumOfTwoIntegers(-3, -7))