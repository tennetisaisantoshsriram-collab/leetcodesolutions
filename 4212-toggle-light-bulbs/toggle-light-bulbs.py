class Solution(object):
    def toggleLightBulbs(self, bulbs):
        d={}
        res=[]
        for i in range(len(bulbs)):
            if bulbs[i] not in d:
                d[bulbs[i]]=1
            else:
                if d[bulbs[i]]==1:
                    d[bulbs[i]]=0
                else:
                    d[bulbs[i]]=1
        
        for i in d:
            if d[i]==1:
                res.append(i)
        return sorted(res)