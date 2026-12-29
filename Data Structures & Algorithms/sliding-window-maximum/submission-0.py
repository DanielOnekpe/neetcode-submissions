class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        """
        1
        max = -10001
        max_k = [1, 2, 2]
        [2, 2, ]

        """

        output = []
        q = collections.deque()
        l = r = 0

        while r < len(nums):
            while q and nums[q[-1]] < nums[r]: 
                # remove any value smaller than the current value at the end of the queue
                q.pop()

            q.append(r) # add current index to the deque

            if l > q[0]: # remove all invalid index from the front the queue
                q.popleft()

            # once r become a valid window by passing k
            if (r + 1) >= k:
                output.append(nums[q[0]])
                l += 1
            r += 1

        return output