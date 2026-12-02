class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}

        for words in strs:
            # Create a frequency map for the current word
            freq = {}
            for char in words:  #This for each words counts the frequency of each letter in the word. 
                freq[char] = freq.get(char, 0) + 1


            key = tuple(sorted(freq.items())) #More efficient then a direct sort, because this limits the word to the number of the alphabet letters, which is 26. So the time complexity is O(n) where n is the length of the word.
            
            if key not in anagrams:
                anagrams[key] = []
            anagrams[key].append(words)

        return list(anagrams.values())
