"""
Given two strings s1 and s2, return true if s2 contains a permutation of s1, or false otherwise.

In other words, return true if one of s1's permutations is the substring of s2.
"""

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        map1, map2 = defaultdict(int), defaultdict(int)
        for c in s1:
            map1[c] += 1
        
        l = 0
        for r in range(len(s2)):
            if (r - l) >= len(s1):
                map2[s2[l]] -= 1
                if map2[s2[l]] == 0:
                    del map2[s2[l]]
                l += 1
            map2[s2[r]] += 1

            if map1 == map2:
                return True
        
        return False
