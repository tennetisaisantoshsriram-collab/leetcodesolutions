class Solution(object):
    def divisorSubstrings(self, num, k):
        b=0
        r=0
    
        stri=str(num)
        for i in range(len(stri)):
            if i+k-1<len(stri):
                d=int(stri[i:i+k])
        
                if d!=0 and num%d==0:
                    r+=1
        return r
        