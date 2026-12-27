class Solution:

    def encode(self, strs: List[str]) -> str:
        code = ""

        for s in strs:
            code += str(len(s))
            code += "#"
            code += s

        return code


    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0

        while i < len(s):
            word = ""
            delim = s.find("#",i)
            length = int(s[i:delim])
            i = delim + 1

            print(i)

            for j in range(length):
                word += s[i]
                i += 1

            decoded.append(word)

        return decoded
                
