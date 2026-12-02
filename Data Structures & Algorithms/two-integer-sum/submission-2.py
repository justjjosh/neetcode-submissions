class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #store index of numbers in a hashmap
        seen = {}
        #loop through nums and get the compliment as well
        for index, num in enumerate(nums):
            compliment = target - num
            #search for compliment in list of nunmbers and return the list of their indices
            if compliment in seen:
                return [seen[compliment], index]
            else:
                seen[num] = index
                