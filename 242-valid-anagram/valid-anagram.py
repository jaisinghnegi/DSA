class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        def count_word(s):
            counts = {}
            for ch in s:
                counts[ch] = counts.get(ch, 0) + 1
            return counts
        return count_word(s) == count_word(t)