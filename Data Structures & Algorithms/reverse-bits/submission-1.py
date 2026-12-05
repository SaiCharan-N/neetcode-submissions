class Solution:
    def reverseBits(self, n: int) -> int:
        binary = ""
        for i in range(32):
            if n&1==1:
                binary+='1'
            else:
                binary+='0'
            n>>=1
        return int(binary,2)