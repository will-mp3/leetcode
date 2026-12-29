"""
You are given a string s and an integer k. You can choose any character of the string and change it to any other uppercase English character. You can perform this operation at most k times.

Return the length of the longest substring containing the same letter you can get after performing the above operations.
"""

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = defaultdict(int)
        res = 0

        l = 0
        for r in range(len(s)):
            count[s[r]] += 1

            while (r - l + 1) - max(count.values()) > k:
                count[s[l]] -= 1
                l += 1

            res = max(res, r - l + 1)
        
        return res

"""
this solution uses a sliding window with a defaultdict counting how often each character appears inside the window.
a window is valid when the characters that are not the most frequent one can all be replaced, which means
(window length) - (count of the most frequent character) <= k.
we move the right pointer one character at a time and increment that character's count.
if the window becomes invalid, we shrink it from the left, decrementing the count of each character we drop, until it is valid again.
after each step the window is valid, so we update res with the max of res and the current window size.
for example, with k = 2 the window [A,B,B,A,B] is valid (5 - 3 = 2), but growing it to [A,B,B,A,B,A] makes it invalid (6 - 3 = 3 > 2),
so we move the left pointer until the window is valid again.
time complexity is O(n): each pointer moves at most n times, and max(count.values()) scans at most 26 keys since s is uppercase English letters.
space complexity is O(1), since the count map holds at most 26 entries.
"""
