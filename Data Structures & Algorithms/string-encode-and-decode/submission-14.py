class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        for s in strs:
            encoded_str += str(len(s)) + "@" + s
        return encoded_str

    def decode(self, s: str) -> List[str]:
        decoded_strs = []

        l = 0

        # 5@hello5@world

        while l < len(s):
            j = l

            while s[j] != "@":
                j += 1
            
            length = int(s[l:j])
            decoded_strs.append(s[j+1:length + j + 1])
            l = length + j + 1
        
        return decoded_strs
