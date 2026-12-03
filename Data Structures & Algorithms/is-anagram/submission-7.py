class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):          # quick reject — different lengths can't be anagrams
            return False
    
        count = [0] * 26              # fixed-size array for 'a'..'z'
        for ch in s:
            count[ord(ch) - ord('a')] += 1
        for ch in t:
            count[ord(ch) - ord('a')] -= 1
    
        return all(c == 0 for c in count)