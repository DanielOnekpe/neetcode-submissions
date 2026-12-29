class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        res = 0
        l = 0

        for r in range(len(s)):
            # increase window so update count of current char
            count[s[r]] = 1 + count.get(s[r], 0)

            # while window len - most frequent value is greater than k
            # reduce the size of the window
            while r - l + 1 - max(count.values()) > k:
                count[s[l]] -= 1
                l += 1  

            # window is now valid so check if this is the longest substring
            res = max(res, r - l + 1)

        return res         