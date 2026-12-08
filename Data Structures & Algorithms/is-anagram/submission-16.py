class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # given: two strings s and t
        # goal: return True if the two are anagrams of each other otherwise False
        # approach: one approach is to create a hashmap for each storing the char as keys and their count as values then compare the hashmaps. Another is to create a hashmap for one s then loop over the next and remove characters from the first hashmap if the characters match. if at any point there are no characters left or you encounter a character that isn't in the hashmap, return False. Else after the loop, return True
        # time: O(n)
        # space: O(n)

    
        dict_s = {}

        # first check if the lengths are equal else early return
        if len(s) != len(t):
            return False

        # fill the hashmap
        for c in s:
            count = dict_s.get(c, 0) + 1
            dict_s[c] = count
        
        for c in t:
            count = dict_s.get(c, 0)

            if count == 0:
                return False
            else:
                count -= 1
                dict_s[c] = count
                
        return True 