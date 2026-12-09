class Solution(object):
    def searchRange(self, nums, target):
        a = -1
        b = -1

        left = 0
        right = len(nums) - 1

        # Find first occurrence
        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                a = mid
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        left = 0
        right = len(nums) - 1

        # Find last occurrence
        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                b = mid
                left = mid + 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return [a, b]