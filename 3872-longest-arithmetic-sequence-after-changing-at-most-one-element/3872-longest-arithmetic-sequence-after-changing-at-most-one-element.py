class Solution(object):
    def longestArithmetic(self, nums):
        n = len(nums)
        left = [2] * n
        right = [2] * n

        left[0] = 1
        right[n-1] = 1

        for i in range(2, n):
            if nums[i]-nums[i-1] == nums[i-1]-nums[i-2]:
                left[i] = left[i-1]+1

        for i in range(n-3, -1, -1):
            if nums[i+1]-nums[i] == nums[i+2]-nums[i+1]:
                right[i] = right[i+1]+1

        count = 3

        for i in range(n):
            if i > 0:
                count = max(count, left[i-1]+1)

            if i < n-1:
                count = max(count, right[i+1]+1)

            if 0 < i < n-1:
                diff = nums[i+1]-nums[i-1]

                if diff % 2 == 0:
                    diff = diff // 2
                    length = 3

                    if i > 1 and nums[i-1]-nums[i-2] == diff:
                        length += left[i-1]-1

                    if i < n-2 and nums[i+2]-nums[i+1] == diff:
                        length += right[i+1]-1

                    count = max(count, length)

        return count