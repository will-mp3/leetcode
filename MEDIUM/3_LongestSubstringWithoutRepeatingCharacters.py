"""
Given a string s, find the length of the longest substring without duplicate characters.
"""

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        q = deque()
        res = 0
        for c in s:
            while c in q:
                q.popleft()
            q.append(c)
            res = max(res, len(q))

        return res

"""
this solution uses a sliding window, with a deque holding the characters of the current window in order.
we walk through s one character at a time. before adding c to the right end of the window,
we pop characters off the left end until c is no longer in the deque, which guarantees the window stays duplicate free.
since the deque only ever holds the current window, its length is the window size, so we update res with max(res, len(q)) after every append.
once the loop completes, res holds the longest duplicate free window seen.
time complexity is O(n * min(n, m)), where m is the size of the character set: each character is appended and popped at most once,
but each `c in q` check scans the deque, which can hold up to min(n, m) characters.
space complexity is O(min(n, m)) for the deque.
"""
