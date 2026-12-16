class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        residuo = [1]*n
        for i in range(1,n):
            residuo[i]=residuo[i-1]*nums[i-1]
        postfix = 1
        for i in reversed(range(n)):
            residuo[i] *= postfix
            postfix *= nums[i]
        return residuo