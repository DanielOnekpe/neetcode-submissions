class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r = 0, len(nums) - 1

        while l <= r:
            m = (l + r) // 2
            if nums[m] == target:
                return m
            if(nums[l] <= nums[m]): # left side is sorted
                if(nums[l] <= target and target <= nums[m]): # target in range
                    r = m
                else:
                    l = m + 1
            else:
                if(nums[m] <= target and target <= nums[r]): # target in range
                    l = m
                else:
                    r = m - 1
        
        return -1

