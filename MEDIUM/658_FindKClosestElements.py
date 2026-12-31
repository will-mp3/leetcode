"""
Given a sorted integer array arr, two integers k and x, return the k closest integers to x in the array. The result should also be sorted in ascending order.

An integer a is closer to x than an integer b if:

|a - x| < |b - x|, or
|a - x| == |b - x| and a < b
"""

class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l, r = 0, len(arr) - k

        while l < r:
            m = (l + r) // 2
            if x - arr[m] > arr[m + k] - x:
                l = m + 1
            else:
                r = m

        return arr[l:l+k]

"""
Since arr is sorted, the k closest elements always form a contiguous window, so this solution binary searches for the window's starting index.
The start can be anywhere from 0 to len(arr) - k, which are the initial values of l and r.
For each midpoint m, we compare arr[m], the first element of the window starting at m, with arr[m + k], the first element just past it.
If arr[m] is farther from x than arr[m + k], the window should start further right, so l moves to m + 1.
Otherwise, the best window starts at m or earlier, so r moves to m. Ties also move r, since the smaller element is preferred.
The differences are compared without absolute values so that duplicates are handled correctly. For example, if arr[m] == arr[m + k] and both are less than x, 
the absolute distances would tie and wrongly move the search left, while the signed comparison correctly moves it right.
The time complexity is O(log(n - k) + k), for the binary search and the final slice, and the space complexity is O(1) excluding the output.
"""
