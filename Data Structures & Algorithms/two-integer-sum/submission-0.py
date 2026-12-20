class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # for each number in the list, track what needs
        # to be added to it to reach target sum
        differences = {}
        nums_length = len(nums)
        for i in range(nums_length):
            needed_difference = target - nums[i]
            if needed_difference in differences:
                return [differences[needed_difference], i]
            else:
                differences[nums[i]] = i
        