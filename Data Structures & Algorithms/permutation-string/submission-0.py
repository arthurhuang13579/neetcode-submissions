class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1d = {}
        for i in s1:
            s1d[i] = 1 + s1d.get(i, 0)
        
        

        curr = {}
        l = 0
        for r in range(len(s2)):
            curr[s2[r]] = 1 + curr.get(s2[r], 0)

            if r - l + 1 > len(s1):
                curr[s2[l]] -= 1
                if curr[s2[l]] == 0:
                    del curr[s2[l]]
                l += 1

            if s1d == curr:
                return True
        return False
                
        