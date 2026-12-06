# 11. Container With Most Water

# You are given an integer array height of length n. There are n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]).
# Find two lines that together with the x-axis form a container, such that the container contains the most water.
# Return the maximum amount of water a container can store.
# Notice that you may not slant the container. 
# Example 1:
# Input: height = [1,8,6,2,5,4,8,3,7]
# Output: 49
# Explanation: The above vertical lines are represented by array [1,8,6,2,5,4,8,3,7]. In this case, the max area of water (blue section) the container can contain is 49.
# Example 2:
# Input: height = [1,1]
# Output: 1 
# Constraints:
# n == height.length
# 2 <= n <= 105
# 0 <= height[i] <= 104

'''
SO BASICALLY THERE ARE TWO WALLS THAT ACT AS CONTAINER WHICH IS RECTANGULAR AND THERE ARE SERIS OF WALLS GIVEN AT EVERY WALL CALCULATE THE VALUE OF WATER IT CONTAINS AND THEN UPDATE THE MAX AREA IT CAN BE OCCUPIED AND THEN RETURN THE MAX AREA AS THE ANSWER AS IT HOLDS MORE WATER


LOGIC:
1> JUST CALCULATTE THE VALUE AT EVERY POINTER
2> UPDATE THE MAX VALUE
3> NOW IF THE LEFT WALL HEIGHT <= RIGHT WALL - INCREMENT - BECAUSE IF ANY WALL IS LOWER THAN THE OTEHR THE WATER SPILLS
4> NOW IF THE RIGHT WALL IS MUCH GREATER TOO DECREMENT RIGHT POINTERS - SAME REASON
'''

class Solution:
    def maxArea(self, height: list[int]) -> int:
        maxarea = 0
        left = 0
        right = len(height) - 1
        while left < right:
            area = min(height[left], height[right]) * (right - left)
            maxarea = max(maxarea, area)
            if height[left] <= height[right]:
                left+=1
            else:
                right-=1
        return maxarea