# 248. Move Zeros to End
# Given an integer array nums, move all the 0's to the end of the array. The relative order of the other elements must remain the same.
# This must be done in place, without making a copy of the array.
# Example 1:
# Input: nums = [0, 1, 4, 0, 5, 2]
# Output: [1, 4, 5, 2, 0, 0]
# Explanation:
# Both the zeroes are moved to the end and the order of the other elements stay the same
# Example 2:
# Input: nums = [0, 0, 0, 1, 3, -2]
# Output: [1, 3, -2, 0, 0, 0]
# Explanation:
# All 3 zeroes are moved to the end and the order of the other elements stay the same
'''
LOGIC:
USE TWO POINTERS
1> LEFT POINTER IT KEEPS TRACK OF NON ZERO ELEMENTS
2> RIGHT ITERATES THROUGH THE ARRAY LEFT TO RIGHT
3> IF WHILE ITERATING THE RIGHT POINTER COMES ACROSS 0 SWAP IT WITH NON_ZERO OR LEFT POINTER 
4> INCREMENT LEFT BY 1  AFTER SWAPPING 
WHY ARE WE DOING THIS, BECAUSE AS THE PROBLEM STATES THE ZEROES SHOULD BE IN THE END AND THE NON - ZEROES  SHOULD BE AT THE BEGINNNING SO BY PUSHING THE NON-ZEROS TO FRONT WE ARE SOLVING THE PROBLEM
'''
class Solution:
    def moveZeroes(self, nums):
        left = 0
        for right in range(len(nums)):
            if nums[right] != 0:
                nums[left], nums[right] = nums[right], nums[left]
                left+=1
if __name__ == "__main__":
    nums = [0, 1, 0, 3, 12]
 
    solution = Solution()
    solution.move_zeroes(nums)
 
    print(*nums)