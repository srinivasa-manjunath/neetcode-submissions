class Solution:

    def encode(self, strs: List[str]) -> str:
        new_str = ""

        for s in strs:
            new_word = f"{len(s)}#{s}"
            new_str += new_word
        return new_str

    def decode(self, s: str) -> List[str]:
        i = 0
        words = []
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            num = int(s[i:j])
            i = j+1
            word = s[i : i+num]
            words.append(word)
            i += num
        return words
            