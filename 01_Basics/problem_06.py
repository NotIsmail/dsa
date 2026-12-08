# 116. Find missing number
# Given an integer array of size n containing distinct values in the range from 0 to n (inclusive), return the only number missing from the array within this range.
# Example 1:
# Input: nums = [0, 2, 3, 1, 4]
# Output: 5
# Explanation:
# nums contains 0, 1, 2, 3, 4 thus leaving 5 as the only missing number in the range [0, 5]
# Example 2:
# Input: nums = [0, 1, 2, 4, 5, 6]
# Output: 3
# Explanation:
# nums contains 0, 1, 2, 4, 5, 6 thus leaving 3 as the only missing number in the range [0, 6]
'''
LOGIC:
1> SORT - EASY TO FIND THE MISSING NUMBER THAT WAY
2> USE THE LENGTH AND COMPARE AND INDICES WITH THE GIVEN ELEMENTS
3> WHICHEVER DON'T MATCH, U RETURN THAT INDEX (THAT WILL BE OUR MISSING VALUE)
4> IF IT OUT OF THE LOOP AND AN UNUSED VALUE JUST RETURN I+1 OUTSIDE OF LOOP, THAT IS IN THE CONDITIONAL EVERY VALUE WAS FOUND AND THEN EVERY CONDITION WAS FALSE AND THERE WAS NO MISSING VALUES IN BETWEEN, THEN U KNOW EITHER THE FIRST OR THE LAST VALUE IS MISSING
'''
# CODE
class Solution:
    def missingNumber(self, nums):
        nums.sort()
        for i in range(len(nums)):
            if i != nums[i]:
               return i
        return i+1