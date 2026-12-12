class Solution(object):
    def maxProduct(self, nums):
        nums = [abs(i) for i in nums]
        nums.sort()

        largest = nums[-1]
        second_largest = nums[-2]

        return largest * second_largest * 10**5