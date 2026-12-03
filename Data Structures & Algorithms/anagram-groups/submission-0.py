class Solution:
    #methodolgy: if the sorted versions of the words are = then they belong in the same group 
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups={}
         
        for s in strs:
            key= ''.join(sorted(s))

            if key not in groups:
                groups[key]=[]
            groups[key].append(s)

        return list(groups.values())