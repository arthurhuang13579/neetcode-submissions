class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if s == "":
            return 0
        length = 1

        l = 0
        r = 1

        while r < len(s):
            if s[r] not in s[l:r]:
                length = max(length, r - l + 1)
            else:
                while s[l] != s[r]:
                    l += 1
                l += 1
            r += 1
        return(length)
        