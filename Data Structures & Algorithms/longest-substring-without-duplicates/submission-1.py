class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0
        count = [0] * 128
        result = 0

        while r < len(s):
            if count[ord(s[r])] >= 1:
                while l < len(s) and count[ord(s[r])] >= 1:
                    count[ord(s[l])] -= 1
                    l += 1
            else:
                count[ord(s[r])] += 1
                result = max(result, r - l + 1);
                r += 1
        return result
