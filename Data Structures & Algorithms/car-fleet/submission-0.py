class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        """
         1 2 3 4 5 6 7 8 9 10
                           ^
                           3
                           ^
                           2

         How long will it take to get there
         ceiling of this calculation
             target - position / speed

         position is later and the time it will to get there is faster
         remove that position from the stack

         If the position is earlier than
         target = 10
         position = 1, speed = 3, ttt = 10 - 1 / 3 = 3
         position = 4, speed = 2, ttt = 10 - 4 / 2 = 3

         because there time to target is the same and position of 1 is less than position 4 pop from the stack

         target = 10
         position = 4, speed = 2, ttt = 10 - 4/ 2 = 3
         position = 1, speed = 2, ttt = 10 - 1/ 2 = 5
         position = 0, speed = 1, ttt = 10 - 0/ 1 = 10
         position = 7, speed = 1, ttt = 10 - 7 / 1 = 3
        [4, 3]
        [1, 5]
         [0, 10]

        sort by the the position and then calculate if it takes longer to get to the front 

         [ 7, 3], [1, 5], [0, 10]
         if position is smaller than curr and ttt is less than or equals make a fleet
             keep the later one

        """

        pair = [(p, s) for p, s in zip(position, speed)]
        pair.sort(reverse=True)

        fleets = 1
        prev_time = (target - pair[0][0]) / pair[0][1]

        for i in range(1, len(pair)):
            curr_car = pair[i]
            curr_time = (target - curr_car[0]) / curr_car[1]

            if curr_time > prev_time:
                fleets += 1
                prev_time = curr_time
        
        return fleets
