class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = 0
        h = {}
        for n in nums:
            h[n] = h.get(n,0) + 1
            if h[n] > len(nums)//2:
                return n
            
