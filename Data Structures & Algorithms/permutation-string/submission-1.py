class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        """
        Sliding window:
        if a character doesnt exist in the map 
            set the l character to be after that character
            while the l <= r 
                essentially if a character exists in the map increase by 1
        else:
            if the character is in the map update the count of the char
            if the len of the window is the same as len of s1:
                we start calling a check if the characters are empty
            else:
                decrease the window size by 1
                adding the missing value

        """
        def check(count: map, count2):
            if len(count) != len(count2):
                return False

            for key, value in count.items():
                if key not in count2:
                    return False
                if count[key] != count2[key]:
                    return False
            
            return True

        if len(s1) > len(s2):
            return False

        count = {}
        count2 = {}
        l = 0

        for i in range(len(s1)):
            count[s1[i]] = 1 + count.get(s1[i], 0)
        
        for r in range(len(s2)):
            count2[s2[r]] = 1 + count2.get(s2[r], 0)
            if s2[r] not in count:
                count2 = {}
                l = r + 1
            else:
                while r - l + 1 > len(s1):
                    count2[s2[l]] -= 1
                    l += 1
                print(l, r)
                if check(count, count2):
                    return True
        
        return False







