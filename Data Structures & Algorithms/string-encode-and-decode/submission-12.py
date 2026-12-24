class Solution:

    def encode(self, strs: List[str]) -> str:
        # given: a list of strings
        # goal: encode to a single string
        # pattern: 
        # approach: 
        # - use a delimiter, some sort character/symbol to separate strings
        # - need the length of the string as well
        # - i.e. 5$Hello5$World

        encoded_str = ""

        for s in strs:
            encoded_str += str(len(s)) + '$' + s
        return encoded_str

    def decode(self, s: str) -> List[str]:
        # given: an encoded string 
        # goal: decode the string, i.e. separate the string into a list of strings
        # pattern: two-pointers?
        # approach:
        # - loop over the entire string
        # i.e. 5$Hello5$World
        # time: O(m + n)
        # space: O(m + n)

        res = []

        l = 0 

        while l < len(s):
            j = l

            while s[j] != '$':
                j += 1
        
            length = int(s[l:j]) 
            new_str = ""
            l = j + 1

            while length > 0:
                new_str += s[l]
                length -= 1
                l += 1

            res.append(new_str)
        return res


        
