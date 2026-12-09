class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #keep the count of numbers
        number_count = {}
        #loop through nums and add to each number count, else, initialize
        for num in nums:
            if num in number_count:
                number_count[num] += 1
            else:
                number_count[num] = 1
        #sort number_count in descending order by values rather than keys
        sorted_number_count = sorted(number_count.items(), key=lambda item:item[1], reverse=True)
        return [number for number, count in sorted_number_count[:k]]