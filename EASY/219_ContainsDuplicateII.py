"""
Given an integer array nums and an integer k, return true if there are two distinct indices i and j in the array such that nums[i] == nums[j] and abs(i - j) <= k.
"""

class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        window = set()
        l = 0

        for i in range(len(nums)):
            if i - l > k:
                window.remove(nums[l])
                l += 1
            if nums[i] in window:
                return True
            window.add(nums[i])
        return False
