class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}
        def prev_steps(remainder):
            if remainder == 1:
                memo[remainder] = 1
                return 1
            if remainder == 2:
                memo[remainder] = 2
                return 2
            if remainder in memo:
                return memo[remainder]
            memo[remainder] = prev_steps(remainder - 1) + prev_steps(remainder - 2)
            return memo[remainder]
        prev_steps(n)
        return memo[n]



        
                
        