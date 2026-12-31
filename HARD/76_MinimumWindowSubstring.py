"""
Given two strings s and t of lengths m and n respectively, 
return the minimum window substring of s such that every character in t (including duplicates) is included in the window. 

If there is no such substring, return the empty string "".

The testcases will be generated such that the answer is unique.
"""

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""

        countT, window = defaultdict(int), defaultdict(int)
        for c in t:
            countT[c] += 1
        
        have, need = 0, len(countT)
        res, resLen = [-1, -1], float("inf")
        l = 0

        for r in range(len(s)):
            c = s[r]
            window[c] += 1

            if c in countT and window[c] == countT[c]:
                have += 1
            
            while have == need:
                if (r - l + 1) < resLen:
                    res = [l, r]
                    resLen = r - l + 1
                window[s[l]] -= 1
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have -= 1
                l += 1
            
        l, r = res
        return s[l:r+1] if resLen != float("inf") else ""

"""
This solution uses a sliding window that expands until it contains every character of t, then shrinks to find the shortest valid window.
countT stores how many of each character are needed, and window stores how many of each character the current window has.
Rather than comparing the two maps on every step, need is the number of distinct characters in t, 
and have is the number of those characters whose required count is currently met.
As r moves right, s[r] is added to the window. If its count now exactly equals the required count, have increases by 1. 
Checking for equality ensures that extra copies of the same character are not counted again.
While have equals need, the window is valid, so it is saved if it is the shortest so far. Then s[l] is removed and l moves right. 
If that drops a needed character below its required count, have decreases by 1 and the window goes back to expanding.
If no valid window was ever found, resLen is still infinity and the empty string is returned.
The time complexity is O(m + n), where m and n are the lengths of s and t, since l and r each pass through s at most once.
The space complexity is O(k), where k is the number of distinct characters in s and t.
"""
