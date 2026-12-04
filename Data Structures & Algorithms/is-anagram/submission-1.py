class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen={}
        if len(s)!=len(t):
            return False
        
        for i in s:
            if i not in seen:
                seen[i]=1
            else:
                seen[i]+=1
        for n in t:
            if n in seen and seen[n]>0:
                seen[n]-=1
            else:
                return False 
        return all(v == 0 for v in seen.values())