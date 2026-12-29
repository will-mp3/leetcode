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

"""
This solution keeps a sliding window of the previous k elements in a hash set.
For each index i, if the window's left edge l is more than k positions behind, nums[l] is removed from the set and l moves forward.
Every value left in the set is then within k indices of i, so if nums[i] is already in the set, a valid pair exists and we return True.
Otherwise, nums[i] is added to the set. If the loop finishes without finding a match, we return False.
The set never holds duplicates, since we return as soon as one is found, so removing nums[l] is always safe.
The time complexity is O(n), since each element is added and removed at most once with O(1) average set operations.
The space complexity is O(min(n, k)), since the set never holds more than k + 1 elements.
"""
