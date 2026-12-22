class Solution:
    def getConcatenation(self, nums):
        nums.extend(nums)
        return nums
        