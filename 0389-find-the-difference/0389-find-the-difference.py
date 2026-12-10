class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        occur = defaultdict(int)
        for l in s: 
            occur[l]+=1
        for w in t: 
            occur[w]+=1
        for x in t: 
            if occur[x] % 2 !=0: 
                return x
