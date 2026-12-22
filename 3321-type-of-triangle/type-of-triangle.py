class Solution(object):
    def triangleType(self, nums):
        if len(nums)==3:
            if len(set(nums))==1:
                return "equilateral"
            elif nums[0]==nums[1] and nums[0]+nums[1]>nums[2]:
                return "isosceles"
            elif nums[1]==nums[2] and nums[1]+nums[2]>nums[0]:
                return "isosceles"
            elif nums[0]==nums[2] and nums[0]+nums[2]>nums[1]:
                return "isosceles"
            elif len(set(nums))!=2 and (nums[0]+nums[1]>nums[2]) and (nums[1]+nums[2]>nums[0]) and (nums[0]+nums[2]>nums[1]):
                return "scalene"
            else:
                return "none"
        else:
            return "none"
        