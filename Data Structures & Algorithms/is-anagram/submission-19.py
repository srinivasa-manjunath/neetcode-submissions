class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        freq = {}

        if len(s) != len(t):
            return False

        for c in s:
            if c in freq:
                freq[c] += 1
            else:
                freq[c] = 1
        
        for ch in t:
            if ch not in freq:
                return False
            freq[ch] -= 1

            if freq[ch] < 0:
                return False
        return True