class Solution:
    def findMin(self, nums: List[int]) -> int:
        #we will have two conditionals
        l, r = 0, len(nums)-1
        #a while loop
        while l < r:
            #since it is sorted, if the l < r, that must mean that the l is the lowest number so return it
            if nums[l] < nums[r]:
                return nums[l]
            m = (l + r) // 2
            #if the middle number is greater than the number at the right, then the lowest must be to the right of m
            if nums[m] > nums[r]:
                #there is no need to move l to the middle since we are sure it cannot be the lowest so just move one step past it
                l = m + 1
            #final check: lowest to the left of m
            if nums[m] < nums[r]:
                #the lowest must either be at the middle or to the left of m
                r = m
        return nums[l]



     
        


        