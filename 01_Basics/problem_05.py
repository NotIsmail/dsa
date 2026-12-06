# 977. Squares of a Sorted Array

# Given an integer array nums sorted in non-decreasing order, return an array of the squares of each number sorted in non-decreasing order. 
# Example 1:
# Input: nums = [-4,-1,0,3,10]
# Output: [0,1,9,16,100]
# Explanation: After squaring, the array becomes [16,1,0,9,100].
# After sorting, it becomes [0,1,9,16,100].
# Example 2:
# Input: nums = [-7,-3,2,3,11]
# Output: [4,9,9,49,121] 
# Constraints:
# 1 <= nums.length <= 104
# -104 <= nums[i] <= 104
# nums is sorted in non-decreasing order. 
# Follow up: Squaring each element and sorting the new array is very trivial, could you find an O(n) solution using a different approach?

'''
LOGIC:
1> WE KNOW THAT ARRAY IS ALREADY SORTED AND UPON SQUARING AT THE SAME PLACE WILL RESULLT IN NON SORTED ORDER
2> NOW WE DON'T HAVE TO SORT IT AGAIN HENCE NOT EVEN CREATE NEW ARRAY DUE TO TIIME AND SPACE COMPLEXITY INCREASING
3> HENCE WHAT WE DO IS JUST SET TWO POINTERS ON LEFT AND RIGHT AND THEN ABSOLUTE THE VALUES OF THE ARRAY ON LEFT AND RIGHT POINTER AND NOW IF LEFT ELEMENT IS BEIIGGER, SQUARE AND SEND IT TO THE ANSWER ARRAY
4> IF RIGHT THEN SEND THAT FIRST
5> VERY IMPORTANT ITERATE  ARRAY FROM THE LAST BECAUSE AS IT IS DDESCENDING ORDER THE BIGGER ONE GOES FIRST IN THIS ANSWER ARRAY APPENDING
'''

class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        ans = [0] * len(nums)
        right = len(nums)-1
        left = 0
        for i in range(len(nums)-1, -1, -1):
            if abs(nums[left]) > abs(nums[right]):
                ans[i] = nums[left]**2
                left+=1
            else:
                ans[i] = nums[right]**2
                right-=1
        return ans