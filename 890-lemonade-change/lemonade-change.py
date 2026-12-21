class Solution(object):
    def lemonadeChange(self, bills):
        c5=0
        c10=0
        c20=0
        money=0
        for i in range(len(bills)):
            if bills[i]==5:
                c5+=1
            elif bills[i]==10 and c5>=1:
                c5-=1
                c10+=1
            
            elif bills[i]==20 and c5>=1 and c10>=1:
                c5-=1
                c10-=1
                c20+=1
            elif bills[i]==20 and (c5>=3):
                c5-=3
                c20+=1
            else:
                return False
        return True



        