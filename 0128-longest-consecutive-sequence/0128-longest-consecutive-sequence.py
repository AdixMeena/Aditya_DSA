class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        longest = 0

        for x in seen:
            if x - 1 not in seen:          # x starts a sequence
                end = x
                while end + 1 in seen:
                    end += 1
                longest = max(longest, end - x + 1)

        return longest