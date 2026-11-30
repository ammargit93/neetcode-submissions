class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        h = defaultdict(list)
        for s in strs:
            table = [0]*26
            for ch in s:
                table[ord(ch)-ord('a')] += 1
            h[tuple(table)].append(s)
        res = []
        for k,v in h.items():
            res.append(v)
        return res