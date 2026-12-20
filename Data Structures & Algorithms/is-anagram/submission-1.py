class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_letters = {}
        for char in s:
            if char in s_letters:
                s_letters[char] += 1
            else:
                s_letters[char] = 1
        t_letters = {}
        for char in t:
            if char in t_letters:
                t_letters[char] += 1
            else:
                t_letters[char] = 1
        for char, occurrences in s_letters.items():
            if char not in t_letters:
                return False
            elif t_letters[char] != s_letters[char]:
                return False
        return True;