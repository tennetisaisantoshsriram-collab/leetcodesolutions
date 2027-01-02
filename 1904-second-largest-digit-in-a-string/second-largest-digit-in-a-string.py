class Solution(object):
    def secondHighest(self, s):
        li=[]
        for i in range(len(s)):
            if s[i].isdigit():
                li.append(int(s[i]))
        
        li=sorted(list(set(li)))

        if len(li)==1 or len(li)==0:
            return -1
        else:
            return li[-2]