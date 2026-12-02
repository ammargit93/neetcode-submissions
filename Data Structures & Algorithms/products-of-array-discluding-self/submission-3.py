class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        suf, pref = [0]*len(nums), [0]*len(nums)
        suf[0]=nums[0]
        pref[-1]=nums[-1]
        for i in range(1,len(nums)):
            suf[i] = suf[i-1]*nums[i]
        for i in range(len(nums)-2,-1,-1):
            pref[i] = pref[i+1]*nums[i]
        for i in range(1,len(nums)-1):
            nums[i] = suf[i-1]*pref[i+1]
        nums[0]=pref[1]
        nums[-1]=suf[-2]
        return nums


