class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        # create dict for s
        s_char_counts = {}
        # create dict for t
        t_char_counts = {}
        # for letter in s:
            # increment value in dict by 1
        for char in s:
            if char not in s_char_counts:
                s_char_counts[char] = 1
            else:
                s_char_counts[char] += 1
        # same for t
        for char in t:
            if char not in t_char_counts:
                t_char_counts[char] = 1
            else:
                t_char_counts[char] += 1
        # compare values for each letter
        for char, occurrences in s_char_counts.items():
            if char not in t_char_counts:
                return False
            elif t_char_counts[char] != occurrences:
                return False
        return True