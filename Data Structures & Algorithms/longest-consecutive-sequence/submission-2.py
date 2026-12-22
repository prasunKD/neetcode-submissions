class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        if len(nums) == 1:
            return 1
        maxl = 0

        for num in nums:
            if num-1 not in nums:
                length = 1
                while num+length in nums:
                    length += 1
                
                maxl = max(maxl, length)
            
        return maxl





        