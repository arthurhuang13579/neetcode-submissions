class Solution:
    def findMin(self, nums: List[int]) -> int:

        left = 0
        right = len(nums) - 1

        minn = nums[0]

        while left <= right:
            if nums[left] <= nums[right]:
                minn = min(minn, nums[left])
                break

            mid = int((left + right) / 2)
            minn = min(minn, nums[mid])

            if nums[left] <= nums[mid]:
                left = mid + 1
                minn = min(minn, nums[left])
            else:
                right = mid - 1
                minn = min(minn, nums[left])
        return minn


        