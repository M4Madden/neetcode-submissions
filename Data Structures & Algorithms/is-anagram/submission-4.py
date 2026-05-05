class Solution:
    def isAnagram(self, s: str, t: str):# -> bool:
        if len(s) != len(t):
            return False
        boolana = False
        for char in s:
            if s.count(char) == t.count(char):
                boolana = True
            else:
                return False
        return boolana


        