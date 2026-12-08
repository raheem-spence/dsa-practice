class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # given: two strings s and t
        # goal: return True if the two are anagrams of each other otherwise False
        # approach: create a hashmap for each storing the char as keys and their count as values then compare the hashmaps
        # time: O(n)
        # space: O(n)

        dict_s = Counter(s)
        dict_t = Counter(t)

        return dict_s == dict_t