class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        elif s == t:
            return s

        td = {}
        for c in t:
            td[c] = 1 + td.get(c, 0)

        
        l = 0
        count = {}
        req = 0
        result = None
        for r in range(len(s)):
            if s[r] in td:
                count[s[r]] = 1 + count.get(s[r], 0)
                if count[s[r]] == td[s[r]]:
                    req += 1
            
            while req == len(td):
                sub = s[l: r+1]
                if result == None or len(sub) < len(result):
                    result = sub
                if s[l] in td:
                    count[s[l]] -= 1
                    if count[s[l]] < td[s[l]]:
                        req -= 1
                l += 1
        
        if result == None:
            return ""
        return result
        