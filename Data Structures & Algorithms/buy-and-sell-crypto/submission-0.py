class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        Keep track of the min price we 
        """
        min_value = 100001
        result = 0

        for i in range(len(prices)):
            if prices[i] < min_value:
                min_value = prices[i]
            else:
                result = max(result, prices[i] - min_value)
        return result
