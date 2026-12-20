class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s= set(nums)
        longest=0
        for n in s:
            long = 0
            if n-1 not in s:
                m=n
                while m in s:
                    long += 1
                    m+=1

            longest = max(longest,long)
        return longest