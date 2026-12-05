class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:

        low = 0
        high = 0
        sum_of_array = 0
        min_len = float('inf')

        while high < len(nums):

            # Reset sum before recalculating
            sum_of_array = 0

            for i in range(low, high + 1):
                sum_of_array += nums[i]

            if nums[high] >= target:
                return 1

            elif sum_of_array < target:
                high += 1

            elif sum_of_array >= target:

                current_len = high - low + 1

                min_len = min(min_len, current_len)

                low += 1

        if min_len == float('inf'):
            return 0

        return min_len
            

        