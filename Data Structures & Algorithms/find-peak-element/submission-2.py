
## intution Input: nums = [2, 8, 1, 3, 4, 2, 6] op - 4
# s= 0 , e = 6  1st time : m=3 if num[mid] > num[start] then
## move start = mid +1 , then 2nd time : s= 4 e = 6 m = 5 then here
# nums[start] > nums[mid] then e = mid - 1  then 3 time: 
#
# 2nd app - where e = mid only and not e = mid -1 
#m =3  , 2nd : m=5 
#
# nums = [2, 8, 1, 3, 4, 5, 6]
#
# m=3 , num[s] < nums[mid] , peak not found left side 
#now s= m , s=3 , e=6  , 2nd m = 5  , peak not found left side 
## s= m , s = 5 , e= 6 m=6   , s=m= 6 return 6 
# if nums[s] > nums[mid] - peak found on right 
##
# nums = 4,3,2,1

class Solution:
    def findPeakElement(self, nums: List[int]) -> int:

        start = 0
        end = len(nums) - 1

        while start < end:

            mid = (start + end) // 2

            # Ascending slope - search right
            if nums[mid] < nums[mid + 1]:
                start = mid + 1

            # Descending slope - search left
            elif nums[mid] > nums[mid + 1]:
                end = mid

        return end





        