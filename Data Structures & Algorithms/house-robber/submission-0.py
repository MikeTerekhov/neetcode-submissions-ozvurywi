class Solution:
    def rob(self, nums: List[int]) -> int:
        # [r1 r2 n n+1]
        # cannot rob adj
        r1 = 0
        r2 = 0
        for n in nums:
            tmp = max(n + r1, r2)
            r1 = r2
            r2 = tmp

        return r2