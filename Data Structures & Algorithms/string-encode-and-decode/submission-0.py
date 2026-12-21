class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""

        for s in strs:
            for c in s:
                res += c + c
            res += '#_'
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        word = ""
        for i in range(0, len(s), 2):
            if i + 1 < len(s):
                nextChar = s[i + 1]

                if s[i] == '#' and nextChar == '_':
                    res.append(word)
                    word = ""
                elif s[i] == s[i + 1]:
                    word += s[i]
        return res


