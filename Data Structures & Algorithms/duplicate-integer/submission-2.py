class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #we must have everything in the array to be unique
        #have a set that stores number in array
        found_numbers = set()
        #iterate and store new numbers in found_numbers
        for num in nums:
            if num in found_numbers:
                return True
            else:
                found_numbers.add(num)
        return False
