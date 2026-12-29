"""
Given n non-negative integers representing an elevation map where the width of each bar is 1, 
compute how much water it can trap after raining.
"""

class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        l, r = 0, n - 1
        maxL, maxR = height[l], height[r]
        res = 0

        while l < r:
            if maxL < maxR:
                l += 1
                maxL = max(maxL, height[l])
                res += maxL - height[l]
            else:
                r -= 1
                maxR = max(maxR, height[r])
                res += maxR - height[r]
        
        return res

"""
The water above any bar is limited by the shorter of the tallest bars to its left and right, minus the height of the bar itself.
This solution uses two pointers starting at opposite ends, with maxL and maxR tracking the tallest bar seen so far from each side.
On each iteration, the pointer on the side with the smaller max moves inward, since that side is the bottleneck: 
a bar at least as tall is already known to exist on the other side, so the water level depends only on the smaller max.
The max is updated before adding the water, so the amount added is never negative. The loop ends when the pointers meet.
The time complexity is O(n), since each bar is visited at most once, and the space complexity is O(1).
"""
