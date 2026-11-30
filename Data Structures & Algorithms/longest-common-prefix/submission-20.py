class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        pref = strs[0]
        for j in range(1,len(strs)):
            element = strs[j]
            i = 0
            while i < min(len(element),len(pref)) and pref[i] == element[i]:
                print(element[i],pref[i],end='')
                i += 1
            print()
            pref = element[:i]
        return pref
                
        