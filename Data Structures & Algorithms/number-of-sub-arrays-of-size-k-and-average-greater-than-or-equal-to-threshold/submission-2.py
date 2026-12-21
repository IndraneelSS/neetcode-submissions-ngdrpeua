class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:

        start = 0
        end = 0
        sum_subarray = 0
        count = 0

        while end < len(arr):

            sum_subarray += arr[end]
            window_length = end - start + 1

            if window_length == k:

                if sum_subarray >= threshold * k:
                    count += 1

                sum_subarray -= arr[start]
                start += 1

            end += 1

        return count