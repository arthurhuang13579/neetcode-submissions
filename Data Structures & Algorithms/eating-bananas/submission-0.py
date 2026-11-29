class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        minn = 1
        maxx = max(piles)
        best = None

        while minn <= maxx:
            mid = int((minn + maxx) / 2)

            total = 0
            for i in piles:
                total += math.ceil(i / mid)
            
            if total <= h:
                best = mid
                maxx = mid - 1
            else:
                minn = mid + 1

        return best
            

        