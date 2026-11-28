def solution(a, b):
    while b:
        carry = (a & b) << 1 
        a = a ^ b 
        b = carry 

    return a 

class MSolution:
    def getSum(self, a: int, b: int) -> int:
        MASK = 0xFFFFFFFF
        MAX = 0x7FFFFFFF

        while b != 0:
            carry = (a & b) << 1

            a = (a ^ b) & MASK
            b = carry & MASK

        if a <= MAX:
            return a

        return ~(a ^ MASK)