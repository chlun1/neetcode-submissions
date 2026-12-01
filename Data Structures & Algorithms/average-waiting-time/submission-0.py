class Solution:
    def averageWaitingTime(self, customers: List[List[int]]):
        t = 0
        res = 0

        for arrival, time in customers:
            t = max(t, arrival) + time
            res += t - arrival

        return res / len(customers)


