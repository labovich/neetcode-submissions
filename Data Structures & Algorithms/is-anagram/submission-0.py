class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        

        counter_s = {}
        counter_t = {}

        for i in s:
            counter_s[i] = counter_s.get(i, 0) + 1

        for i in t:
            counter_t[i] = counter_t.get(i, 0) + 1

        for i in counter_s:
            if counter_s[i] != counter_t.get(i, 0):
                return False

        return True