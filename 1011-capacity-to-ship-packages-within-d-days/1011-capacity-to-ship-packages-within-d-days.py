class Solution:
    def day(self, arr,cap):
        days = 1
        load = 0
        for i in range(len(arr)):
            if (load + arr[i]) > cap:
                days += 1
                load = arr[i]
            else:
                load += arr[i]
        return days


    def shipWithinDays(self, weights: list[int], days: int) -> int:
        summ  = sum(weights)

        low = max(weights)
        high = summ
        ans = -1

        while low <= high:
            mid = (low+high)//2
            if self.day(weights,mid) <= days:
                ans = mid
                high = mid -1
            else:
                low = mid +1
        return ans