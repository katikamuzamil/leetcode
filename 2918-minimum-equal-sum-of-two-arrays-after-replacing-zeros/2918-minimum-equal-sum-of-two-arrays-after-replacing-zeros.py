class Solution(object):
    def minSum(self, nums1, nums2):
        zero1 = nums1.count(0)
        zero2 = nums2.count(0)

        sum1 = sum(nums1) + zero1
        sum2 = sum(nums2) + zero2

        if sum1 < sum2 and zero1 == 0:
            return -1

        if sum2 < sum1 and zero2 == 0:
            return -1

        return max(sum1, sum2)