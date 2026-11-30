# Given an array of integers nums, return the second-largest element in the array. If the second-largest element does not exist, return -1.
# Example 1:
# Input: nums = [8, 8, 7, 6, 5]
# Output: 7
# Explanation:
# The largest value in nums is 8, the second largest is 7
# Example 2:
# Input: nums = [10, 10, 10, 10, 10]
# Output: -1
# Explanation:
# The only value in nums is 10, so there is no second largest value, thus -1 is returned
'''
LOGIC(wrong thinking):
1> we need two loops ? why ? so we can check the next element to to the current element this way we find the largest
2> store it in the first_largest
3> run the loop again, if we find another bigger then replace it as the first largest or we can set the next biggest value as the second largest

(correct thinking):
1> set the first number as largest
2> set a flag that says it has a second value or not and also second_larget = 0
3> iterarte once and find the largest, and store it in largest
4> iterate again and compare with the largest, the if found update with the num and set true for the flag
5> if not found then return -1
'''
class Solution:
    def secondLargestElement(self, nums):
        first_largest = nums[0]
        second_largest = 0
        has_second = False
        for num in nums:
            if num > first_largest:
                first_largest = num
        for num in nums:
            if num < first_largest:
                if not has_second or num > second_largest:
                    second_largest = num
                    has_second = True
        if not has_second:
            return -1
        else:
            return second_largest 
if __name__ == "__main__":
    nums = [8, 8, 5, 3, 5]
 
    solution = Solution()
    print(solution.second_largest(nums))