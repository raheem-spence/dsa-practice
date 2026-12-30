class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""

        for s in strs:
            encoded_str += str(len(s)) + "&" + s
        return encoded_str


    def decode(self, s: str) -> List[str]:
        decoded_strs = []

        l = 0

        while l < len(s):
            j = l

            while s[j] != "&":
                j += 1
            
            length = int(s[l:j])
            string = ""

            #5&hello5&world

            while length > 0:
                string += s[j + 1]
                j += 1
                length -= 1
            l = j + 1
            
            decoded_strs.append(string)

        return decoded_strs






