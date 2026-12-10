
# nums = [2,20,4,10,3,4,5]

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest = 0

        for num in numSet:
            if (num-1) not in numSet:
                # if num-1 in numSet we cont to next num
                # loop goes one cause its not the 
                # begining of the seq
                length = 1
                while (num+length) in numSet:
                    length += 1
                longest = max(longest, length)
        return longest




