import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # banana piles
        # capped til finishing them
        # max number of hourly rate that fits in h hours limit

        l = 1
        r = max(piles)
        k = r
        while l <= r:
            mid = (l + r) // 2
            total_hours = 0
            for banana in piles:
                total_hours += math.ceil(banana / mid)
            if total_hours > h:
                l = mid + 1
            else:
                k = mid
                r = mid - 1
        return k

