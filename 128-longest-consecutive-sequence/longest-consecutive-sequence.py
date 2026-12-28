class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0
        nums = set(nums)
        ls = 0
        for n in nums:
            if n -1 not in nums:
                l = 1
                current = n
                while current + l in nums:
                    l+=1
                ls = max(ls,l)
            
        return ls