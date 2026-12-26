class Solution(object):
    def numTimesAllBlue(self, flips):
        count = 0
        n = len(flips)
        sum = 0
        expected = 0

        for i in range(n):
            sum += i + 1
            expected += flips[i]

            if sum == expected:
                count += 1

        return count