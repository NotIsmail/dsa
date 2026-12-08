# 713. Union of two sorted arrays
# Given two sorted arrays nums1 and nums2, return an array that contains the union of these two arrays. The elements in the union must be in ascending order.
# The union of two arrays is an array where all values are distinct and are present in either the first array, the second array, or both.
# Example 1:
# Input: nums1 = [1, 2, 3, 4, 5], nums2 = [1, 2, 7]
# Output: [1, 2, 3, 4, 5, 7]
# Explanation:
# The elements 1, 2 are common to both, 3, 4, 5 are from nums1 and 7 is from nums2
# Example 2:
# Input: nums1 = [3, 4, 6, 7, 9, 9], nums2 = [1, 5, 7, 8, 8]
# Output: [1, 3, 4, 5, 6, 7, 8, 9]
'''
LOGIC:
1> USE TWO POINTERS, FOR EACH ARRAY, AND AS IT IS SORTED, U UPDATE THE SMALLEST VALUE FROM EITHER ARRAYY
2> IF THEY AREE EQUAL, U UPDATE THE VALUE FROM ONE ARRAY
3> THEN RUN A CHECK THAT IF ANY VALUE IS LEFT IN EITHER ARRAY, U UPDATE IT
4> AND ALWAYS CHECK IF THE ANSWER ARRAY IS EMPTY OR NOT AND THEN IF THE PREV VALUE IS NOT MATCHING THE APPENDING VALUE, THEN APPEND
'''
# code:
class Solution:
    def unionArray(self, nums1, nums2):
        i = 0
        j = 0
        unionarr = []
        current = 0
        while i < len(nums1) and j < len(nums2):
            if nums1[i] < nums2[j]:
                current = nums1[i]
                i+=1
            elif nums1[i] > nums2[j]:
                current = nums2[j]
                j+=1
            else:
                current = nums1[i]
                i+=1
                j+=1
            if not unionarr or unionarr[-1] != current:
                unionarr.append(current)
        while i < len(nums1[i]):
            if not unionarr or unionarr[-1]!=nums1[i]:
                unionarr.append(nums1[i])
            i+=1
        while j < len(nums2[j]):
            if not unionarr or unionarr[-1]!=nums2[j]:
                unionarr.append(nums2[j])
            j+=1
        return unionarr
            
            