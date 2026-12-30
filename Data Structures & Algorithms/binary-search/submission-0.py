class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """
        -1 0 2 4 6 8
        0. 1.2.3 4 5
        l    m     r
               l
        5 + 0 / 2 = 2

        4 6 8
        l.m r 

        left + (right - left) / 2 avoid overflow
        """

        l,r = 0, len(nums) - 1

        while l <= r:
            mid = l + (r - l) // 2
            if(nums[mid] == target):
                return mid
            
            elif nums[mid] > target:
                r = mid - 1
            
            else:
                l = mid + 1

        return -1