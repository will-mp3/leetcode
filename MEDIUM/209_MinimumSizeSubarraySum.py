"""
Given an array of positive integers nums and a positive integer target, return the minimal length of a subarray whose sum is greater than or equal to target. If there is no such subarray, return 0 instead.
"""

class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        l, r = 0, 0
        res, cur = len(nums), 0
        found = False

        while r < len(nums):
            cur += nums[r]
            while cur >= target:
                found = True
                res = min(res, r - l + 1)
                cur -= nums[l]
                l += 1
            r += 1
        
        return res if found else 0
