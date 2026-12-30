class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        """
        7 1 7 2 2 4
        """

        maxArea = 0
        stack = [] # pair (index, height)

        for i, h in enumerate(heights):
            start = i # how far back we can go

            while stack and stack[-1][1] > h: # if current top of stack is larger than current element move back and pop current element cause its too big now
                index, height = stack.pop()
                maxArea = max(maxArea, height * (i - index))
                start = index # because its larger than the current element that element can go back
            
            stack.append([start, h])

        for i, h in stack:
            maxArea = max(maxArea, h * (len(heights) - i))
        
        return maxArea