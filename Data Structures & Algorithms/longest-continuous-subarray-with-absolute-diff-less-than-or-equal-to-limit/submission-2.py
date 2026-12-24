from collections import deque

class Solution:
    def longestSubarray(self, nums, limit):

        start = 0
        end = 0
        max_subarray_length = 0
        max_q = deque()
        min_q = deque()

        while end < len(nums):

            while max_q and max_q[-1] < nums[end]:
                max_q.pop()

            while min_q and min_q[-1] > nums[end]:
                min_q.pop()

            max_q.append(nums[end])
            min_q.append(nums[end])

            while max_q[0] - min_q[0] > limit:

                if nums[start] == max_q[0]:
                    max_q.popleft()

                if nums[start] == min_q[0]:
                    min_q.popleft()

                start += 1

            max_subarray_length = max(
                max_subarray_length,
                end - start + 1
            )

            end += 1

        return max_subarray_length







        