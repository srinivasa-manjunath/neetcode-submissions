class Solution:

    def encode(self, strs: List[str]) -> str:

        res =""

        for s in strs:
           length = len(s)
           temp = f"{length}#{s}"
           res += temp
        return res

    def decode(self, s: str) -> List[str]:

        res = []
        l = 0

        while l < len(s):
            r = l

            while s[r] != "#":
                r+=1
            length = int(s[l:r])
            res.append(s[r+1 : r+1+length])
            l = r+1+length
        return res