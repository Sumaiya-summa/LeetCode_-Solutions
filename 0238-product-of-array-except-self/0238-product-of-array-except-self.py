class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n=len(nums)
        pre_=[1]*n
        suf_=[1]*n
        ans=[1]*n
        for i in range(1,n):
            pre_[i]=pre_[i-1]*nums[i-1]
        for i in range(n-2,-1,-1):
            suf_[i]=suf_[i+1 ]*nums[i+1]
        for i in range(n):
            ans[i]=pre_[i]*suf_[i]
        return ans

        