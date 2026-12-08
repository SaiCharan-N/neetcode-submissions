
class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)

        m1 = [0] * n
        m2 = [0] * n

        m = height[0]

        # Maximum height to the left
        for i in range(1, n):
            m1[i] = m
            m = max(m, height[i])

        m = height[n - 1]

        # Maximum height to the right
        for j in range(n - 2, -1, -1):
            m2[j] = m
            m = max(m, height[j])

        result = 0

        for i in range(n):
            result += max(0, min(m1[i], m2[i]) - height[i])

        return result
