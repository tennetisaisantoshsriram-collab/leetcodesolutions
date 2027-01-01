class Solution(object):
    def pickGifts(self, gifts, k):
        while k>0:
            temp=floor(max(gifts)**0.5)
            gifts.remove(max(gifts))
            gifts.append(temp)
            k-=1
        return int(sum(gifts))
        