class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #calculate strictly everything to the right and store in result
        result = [1] * len(nums)
        #cal to the left
        prefix = 1
        for i in range(len(nums)):
            result[i] = prefix
            prefix *= nums[i]

        #calculate to the left but strictly in place with result
        postfix = 1
        for i in range(len(nums)-1, -1, -1):
            result[i] *= postfix
            postfix *= nums[i]
        return result
       
        


