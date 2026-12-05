class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        d = deque()
        result = []

        l = 0
        
        for r in range(len(nums)):
            while d and nums[d[-1]] < nums[r]:
                d.pop()

            d.append(r)

            if (r - l + 1) > k:
                l += 1
                if d[0] < l:
                    d.popleft()

            if (r - l + 1) == k:
                result.append(nums[d[0]])

        
        return result
        