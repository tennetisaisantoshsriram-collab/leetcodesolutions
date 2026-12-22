class Solution(object):
    def minCostClimbingStairs(self, cost):
        d=[0]*len(cost)
        d[0]=cost[0]
        d[1]=cost[1]
        for i in range(2,len(cost)):
            d[i]=cost[i]+min(d[i-1],d[i-2])
        return min(d[-1],d[-2])