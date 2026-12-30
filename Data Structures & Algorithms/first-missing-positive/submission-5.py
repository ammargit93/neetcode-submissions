class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        cntr = Counter(nums)
        
        for i in range(1,len(nums)+1):
            if i not in cntr:
                return i
        return max(nums)+1

