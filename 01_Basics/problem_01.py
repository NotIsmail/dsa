# Given an array of integers nums and an integer target, find the smallest index (0 based indexing) where the target appears in the array. If the target is not found in the array, return -1
# Example 1:
# Input: nums = [2, 3, 4, 5, 3], target = 3
# Output: 1
# Explanation:
# The first occurence of 3 in nums is at index 1
# Example 2:
# Input: nums = [2, -4, 4, 0, 10], target = 6
# Output: -1
# Explanation:
# The value 6 does not occur in the array, hence output is -1

'''
LOGIC
1> WE SHOULD ITERATE THROUGH THE ARRAY USING A WHILE LOOP WITH THE LOOP I < N
2> IF WE FIND THE TARGET THEN RETURN THE INDEX INSTANTLY
3> ELSE KEEP ITERATING
4> IF ANSWER NOT FOUND BY THE END JUST RETURN -1
'''
class Solution:
    def linear_search(self, nums, target):
        i = 0
        res = 0
        n = len(nums)
        while i < n:
            if nums[i] == target:
                return i
            else:
                i+=1
        return -1
if __name__ == "__main__":
    nums = [4, 2, 7, 2]
    target = 2

    solution = Solution()
    answer = solution.linear_search(nums, target)

    print("Index:", answer)