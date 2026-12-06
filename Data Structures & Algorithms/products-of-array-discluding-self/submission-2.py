
# # Brute Force


# class Solution:
#     def productExceptSelf(self, nums: List[int]) -> List[int]:
#         # We will user inner loops and multiple
#         # everything and skip only if i == j

#         # Create var n which is len of nums
#         # Create var res which is [0] * n so we will have
#         # ready slots to insert
#         # User inner loop skip if i == j

#         n = len(nums)
#         res = [0] * n

#         for i in range(n):
#             prod = 1
#             for j in range(n):
#                 if i == j:
#                     continue
#                 prod *= nums[j]
#             res[i] = prod

#         return res




class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod, zero_cnt = 1, 0
        for num in nums:
            if num:
                prod *= num
            else:
                zero_cnt +=  1
        if zero_cnt > 1: return [0] * len(nums)

        res = [0] * len(nums)
        for i, c in enumerate(nums):
            if zero_cnt: res[i] = 0 if c else prod
            else: res[i] = prod // c
        return res






