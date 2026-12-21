class Solution(object):
    def sumOddLengthSubarrays(self, arr):
        sumi=0

        for i in range(len(arr)):
            for j in range(i,len(arr)):
                if i<=j and  len(arr[i:j+1])%2!=0:
                    sumi+=sum(arr[i:j+1])
        return sumi
                    
        