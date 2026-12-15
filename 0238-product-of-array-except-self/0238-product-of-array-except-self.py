class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n=len(nums)
        ans=[1]*n
        for i in range(1,n):
            ans[i]=ans[i-1]*nums[i-1]

        right=1
        ans[n-1]=ans[n-1]*right
        for i in range(n-2,-1,-1):
            right*=nums[i+1]
            ans[i]=ans[i]*right
        return ans