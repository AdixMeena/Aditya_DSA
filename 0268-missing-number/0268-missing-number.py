class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        nums.sort()
        low, high = 0, len(nums)
        while low < high:
            mid = (low + high) // 2
            if nums[mid] > mid:
                high = mid
            else:
                low = mid + 1
        return low


        # for i in range(0, len(nums)):
        #     for j in range(i , len(nums)):
        #         if nums[i] == nums[j]:




        # n = len(nums)
        # x = [0] * (n + 1)
        # for i in range(0, len(nums)):
        #     x[nums[i]]+=1
        # for i in range(0, len(nums)+1):
        #     if x[i] == 0:
        #         return i





        # n = len(nums)
        # x = [0] * (n + 1)
        # for num in nums:
        #     x[num] += 1
        # for i in range(n + 1):
        #     if x[i] == 0:
        #         return i

        