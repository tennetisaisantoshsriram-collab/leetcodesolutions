class Solution(object):
    def findIntersectionValues(self, nums1, nums2):
        a1=0
        a2=0
        n1=list(set(nums1))
        n2=list(set(nums2))

        for i in range(len(n2)):
            if n2[i] in nums1:
                a1+=nums1.count(n2[i])
        for i in range(len(n1)):
            if n1[i] in nums2:
                a2+=nums2.count(n1[i])
        
        return [a1,a2]
        
        