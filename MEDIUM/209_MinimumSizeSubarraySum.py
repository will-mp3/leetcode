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

"""
This solution uses a sliding window, where cur is the sum of the elements between l and r.
Each iteration adds nums[r] to the window. While the sum is at least target, the window's length is compared to the best length so far,
then nums[l] is removed and l moves forward to check whether a shorter window still works.
This is valid because all numbers are positive, so extending the window always increases the sum and shrinking it always decreases the sum.
The found flag separates the case where the whole array is the shortest valid subarray from the case where no valid subarray exists, 
since res starts at len(nums) in both.
The time complexity is O(n), since l and r each move through the array at most once, and the space complexity is O(1).
"""
