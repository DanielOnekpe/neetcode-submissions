class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        """
        Calculate the amount of time to eat all the bannanas

        IF the that is greater than h 
        result = that value

        1 4 3 2

        1 10

        """

        def calc(piles, speed):
            sum = 0
            for pile in piles:
                sum += math.ceil(float(pile)/ speed)
            print(speed, sum)
            return sum

        l, r = 1, max(piles)
        result = 0

        while l <= r:
            m = (r + l) // 2

            if calc(piles, m) <= h:
                result = m
                r = m - 1
            else:
                l = m + 1
        
        return result

