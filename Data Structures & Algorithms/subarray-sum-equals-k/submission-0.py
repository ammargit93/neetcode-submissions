class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = 0
        curr_sum = 0
        h = {0:1}
        for n in nums:
            curr_sum += n
            if curr_sum-k in h:
                count += h.get(curr_sum-k,0)
            h[curr_sum] = h.get(curr_sum,0) + 1
        return count
