class Solution:
    def total(self,arr,x):
        total = 0
        for i in arr:
            total += math.ceil(i/x)
        return total

    def smallestDivisor(self, nums: list[int], threshold: int) -> int:

        low , high = 1 , max(nums)
        ans = -1

        while low <= high:
            mid = (low+high)//2

            if self.total(nums,mid) <= threshold:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1
        return ans
