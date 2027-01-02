class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        l = 0
        res = []
        while l < len(nums) - 3:
            if l > 0 and nums[l]==nums[l-1]:
                l += 1
                continue
            k = l + 1
            while k < len(nums) - 2:
                if k > 1 and k-1>l and nums[k]==nums[k-1]:
                    k += 1
                    continue
                i = k + 1
                j = len(nums)-1
                while i < j:
                    s = nums[l] + nums[k] +  nums[i] + nums[j]
                    if s < target:
                        i += 1
                    elif s > target:
                        j -= 1
                    else:
                        res.append([nums[l] ,nums[k] ,nums[i] , nums[j]])
                        i += 1 
                        j -= 1
                        while i < j and nums[i]==nums[i-1]:
                            i += 1
                        while i < j and nums[j]==nums[j+1]:
                            j -= 1
                k += 1
            l += 1
        return res
