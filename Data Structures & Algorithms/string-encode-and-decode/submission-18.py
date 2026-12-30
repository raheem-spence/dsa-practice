class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""

        for s in strs:
            encoded_str += str(len(s)) + "&" + s

        print(encoded_str)
        return encoded_str

        # ex. 5&hello5&world

    def decode(self, s: str) -> List[str]:
        decoded_strs = []

        l = 0

        while l < len(s):
            j = l

            while s[j] != "&":
                j += 1
            
            length = int(s[l:j])
            decoded_strs.append(s[j+1: j+1 + length])
            l = length + j + 1

        return decoded_strs