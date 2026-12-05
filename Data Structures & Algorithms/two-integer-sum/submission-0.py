# class Solution:
#     def twoSum(self, nums: List[int], target: int) -> List[int]:
#         for i in range(len(nums)):
#             for j in range(1, len(nums)):
#                 if nums[i] + nums[j] == target:
#                     return [i, j]
#         return []

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # create empty dict
        # use enumerate and store num -> index
        # iterate use diff = target - i
        # if diff in dict and its key != i
        # duplicate fund
        # return i indices[diff]

        map = {}

        for i, n in enumerate(nums):
            map[n] = i

        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in map and i != map[diff]:
                return [i, map[diff]]
        return []