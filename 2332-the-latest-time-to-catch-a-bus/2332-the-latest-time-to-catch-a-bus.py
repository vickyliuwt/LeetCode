class Solution:
    def latestTimeCatchTheBus(self, buses: List[int], passengers: List[int], capacity: int) -> int:
        buses.sort()
        passengers.sort()
        passenger_count = len(passengers)

        passenger_p = 0
        for arrival in buses:
            remaining = capacity
            while remaining and passenger_p < passenger_count and passengers[passenger_p] <= arrival:
                passenger_p += 1
                remaining -= 1

        passenger_p -= 1
        res = buses[-1] if remaining else passengers[passenger_p]
        while res == passengers[passenger_p]:
            passenger_p -= 1
            res -= 1
        return res