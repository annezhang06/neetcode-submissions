class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        values_seen = set()
        for value in nums:
            if value in values_seen:
                return True;
            values_seen.add(value)
        return False;
