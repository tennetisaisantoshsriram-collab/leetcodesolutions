class Solution(object):
    def repeatedNTimes(self, nums):
        n=len(nums)/2

        d={}
        for i in range(len(nums)):
            if nums[i] not in d:
                d[nums[i]]=1
            else:
                d[nums[i]]+=1
        
        for i in d:
            if d[i] ==n:
                return i
        