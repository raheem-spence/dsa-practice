class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # given: an array of strings strs
        # goal: group all anagrams and return them
        # approach: create a hashmap of anagrams where the key if the anagram signature, the frequency of each character it contains, and the value is a list of anagrams with that signature. Return the values of the hashmap as a list
        # time: O(n + m)?
        # space: O(n * k)?

        anagrams = defaultdict(list)

        for s in strs:
            signature = [0] * 26

            for c in s:
                index = ord(c) - ord('a')
                signature[index] += 1

            anagrams[tuple(signature)].append(s)
        
        return list(anagrams.values())