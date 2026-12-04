
class Solution:
    def findDelayedArrivalTime(self, arrivalTime: int, delayedTime: int) -> int:
        aa = arrivalTime + delayedTime

        if aa >= 24:
            return aa - 24
        else:
            return aa
