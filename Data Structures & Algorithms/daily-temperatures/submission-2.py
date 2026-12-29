class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [] # index
        result = [0] * len(temperatures)

        """
        [30, 38, 30, 36, 35, 40, 28]

            while the stack is not empty and if the current temp is greater than the top of the array pop

            if the stack is empty 
                insert 0 to the result
            else
                insert the different between the top of the stack and current index
                addd to the result
            add the current elemtn to the stack
        """

        idx = len(temperatures) - 1

        while idx >= 0:
            while stack and temperatures[idx] >= temperatures[stack[-1]]:
                stack.pop()
            if not stack:
                result[idx] = 0
            else:
                result[idx] = stack[-1] - idx
            stack.append(idx)
            idx -= 1
        
        return result
            