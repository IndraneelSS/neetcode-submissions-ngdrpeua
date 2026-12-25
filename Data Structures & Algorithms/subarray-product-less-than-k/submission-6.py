class Solution:
    def numSubarrayProductLessThanK(self, nums, k):

        start = 0
        end = 0
        product = 1
        count = 0

        if k <= 1:
            return 0

        while end < len(nums):

            product = product * nums[end]




            while start <= end and product >= k:

                product = product // nums[start]
                start += 1


            count += end - start + 1

            end += 1


        return count
