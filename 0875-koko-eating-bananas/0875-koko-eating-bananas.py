class Solution:
    def count(self,arr,mid):
        sum = 0
        for i in arr:
            sum += (i+mid-1)//mid
        return sum

    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low = 1
        high = max(piles)
        ans = high

        while low <= high:

            mid = (low + high)//2

            if self.count(piles,mid) <= h:
                ans = mid
                high = mid -1
            else:
                low = mid+1
        return ans
        