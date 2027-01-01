class Solution(object):
    def numberGame(self, nums):
        arr=[]
        while nums!=[]:
            a1=min(nums)
            nums.remove(min(nums))
            a2=min(nums)
            nums.remove(min(nums))
            arr.append(a2)
            arr.append(a1)
        return arr
        