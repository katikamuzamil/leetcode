class Solution(object):
    def arrayChange(self, nums, operations):
        d={}
        for a in range(len(nums)):
            d[nums[a]]=a
        for i in range(len(operations)):
            old=operations[i][0]
            new=operations[i][1]
            index=d[old]
            nums[index]=new
            del d[old]
            d[new]=index
        return nums