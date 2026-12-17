class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        seen = list(s)
        for b in t:
            if b in seen:
                seen.remove(b)
            else:
                return False
        return True


        