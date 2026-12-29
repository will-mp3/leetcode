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
this solution makes use of a sliding window.
the way this works is we initialize a left and right pointer, the left starts at 0 and the right continuously increments.
as the right pointer goes through the list, if the character is unique we add it to our charSet and calculate a new result.
once a duplicate character is found in our set, we remove the character at the left pointer until the duplicate character (at r) is gone. 
we continuously update the left pointer to shrink the window as this is happening.
as these two results ebb and flow we continue to update our result with the max between the current result and size of current window.
once the loop completes we return our result.
this solution runs in O(n) linear time.
"""