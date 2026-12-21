class Solution(object):
    def reorderSpaces(self, text):
        if len(text)==1:
            return text
        li=list(text.split())
        n=0
        for i in range(len(text)):
            if text[i]==" ":
                n+=1
        t=n
        if len(li)>1:
            n=t//(len(li)-1)
        else:
            n=t
        res=""
        for i in range(len(li)):
            if i==len(li)-1:

                res+=(li[i])
                res+=" "*t
            else:
                res+=li[i]
                res+=" "*n
                t-=n
        return res