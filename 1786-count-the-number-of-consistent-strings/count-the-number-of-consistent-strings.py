class Solution(object):
    def countConsistentStrings(self, allowed, words):
        # ord=[]
        # count=0
        # for i in range(len(words)):
        #     word.append("".join(set(words[i])))
        

        # for i in range(len(word)):
        #     if len(word[i])==len(allowed):
        #         c=0
        #         for j in range(len(allowed)):
        #             if allowed[j] in word[i]:
        #                 c+=1
        #             else:
        #                 break
        #         if c==len(allowed):
        #             count+=1
        #     else:
        #         continue
        r=0

        for i in range(len(words)):
            d={}
            for j in range(len(allowed)):
                if allowed[j] in words[i]:
                    d[j]=words[i].count(allowed[j])
                else:
                    d[j]=0
            count=0
            for k in d:
                count+=d[k]
            if count==len(words[i]):
                r+=1
        return r

        


