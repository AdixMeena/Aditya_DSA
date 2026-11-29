class Solution:

    def bouquets(self, k, day, arr):
        count = 0       # consecutive bloomed flowers
        total = 0       # bouquets made
        for bloom in arr:
            if bloom <= day:
                count += 1
                if count == k:
                    total += 1
                    count = 0
            else:
                count = 0   # a flower that hasn't bloomed breaks the run
        return total

    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        if m * k > len(bloomDay):
            return -1

        low, high = min(bloomDay), max(bloomDay)
        ans = -1

        while low <= high:
            mid = (low + high) // 2
            if self.bouquets(k, mid, bloomDay) >= m:
                ans = mid
                high = mid - 1      # try fewer days
            else:
                low = mid + 1
        return ans