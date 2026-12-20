class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        res = [0] * len(nums)
        pos = len(nums) - 1
        l, r = 0, len(nums) - 1

        while l <= r:
            left = nums[l] * nums[l]
            right = nums[r] * nums[r]
            if left >= right:
                res[pos] = left
                l += 1
            else:
                res[pos] = right
                r -=1
            pos -=1
        return res

# res = [0] * len(nums)          # result list, same length, filled with zeros
# pos = len(nums) - 1            # the last free slot; counts down

# nums[l] * nums[l]              # square (or nums[l] ** 2)
# abs(nums[l]) > abs(nums[r])    # compare without squaring, also works

# res[pos] = ...                 # put the value in the slot
# pos -= 1                       # move to the next free slot
# l += 1                         # move the left pointer inward
# r -= 1                         # move the right pointer inward
# while l <= r:                  # keep l <= r here, so the last element is also used