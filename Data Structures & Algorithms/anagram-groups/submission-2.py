class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #i want the sorted words to be the key and the list of identical other words to be the value
        #if the sorted exists, append to the list of values, else, initialize

        #create an empty hashmap
        found_anag = {}
        for word in strs:
            #if the sorted word is in found_anag
            sorted_word = "".join(sorted(word))
            if sorted_word in found_anag:
                found_anag[sorted_word].append(word)
            else:
                found_anag[sorted_word] = [word]
        return list(found_anag.values())

