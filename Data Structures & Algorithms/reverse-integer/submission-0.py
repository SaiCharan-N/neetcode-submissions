class Solution:
    def reverse(self, x: int) -> int:
        sign=-1 if x<0 else 1
        if sign==-1:
            a=int(str(x)[::-1][:-1])*sign
            return a if pow(-2,31)<=a and pow(2,31)-1>=a else 0
        a=int(str(x)[::-1])
        return a if pow(-2,31)<=a and pow(2,31)-1>=a else 0