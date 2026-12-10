class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #have a prefix and postfix
        prefix = [0] * len(nums)
        postfix = [0] * len(nums)
        #get prefix
        current_prefix = 1
        for i in range(len(nums)):
            new_prefix = nums[i] * current_prefix
            prefix[i] = new_prefix
            current_prefix = new_prefix
        #get postfix
        current_postfix = 1
        for j in range(len(nums)-1, -1, -1):
            new_postfix = nums[j] * current_postfix
            postfix[j] = new_postfix
            current_postfix = new_postfix

        #calculate our result
        result = [0] * len(nums)
        for k in range(len(nums)):
            if k == 0 :
                calc_pre = 1
                result[k] = calc_pre * postfix[k+1]
            elif k == len(nums) - 1:
                calc_post = 1
                result[k] = prefix[k-1] * calc_post
            else:
                result[k] = prefix[k-1] * postfix[k+1]
        return result

                


