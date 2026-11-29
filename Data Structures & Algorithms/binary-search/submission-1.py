class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low = 0
        mid = int(len(nums) / 2)
        high = len(nums) - 1
        
        while True:
            if target == nums[mid]:
                return mid
            elif target < nums[mid]:
                high = mid - 1
            else:
                low = mid + 1
            mid = int((high + low) / 2)

            if low > high:
                return -1
        