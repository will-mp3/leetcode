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

"""
Two strings are permutations of each other exactly when their character counts match.
This solution counts the characters of s1 in map1, then slides a window of length len(s1) across s2, tracking the window's counts in map2.
Before adding s2[r], if the window is already full, the leftmost character's count is decremented and l moves forward.
Counts that reach 0 are deleted, since a leftover key with a value of 0 would make the maps unequal even when the counts match.
If the maps are equal at any point, the window is a permutation of s1 and we return True. Otherwise, we return False after the loop.
The time complexity is O(n + m), where n and m are the lengths of s1 and s2, since each map comparison checks at most 26 lowercase letters.
The space complexity is O(1), since each map holds at most 26 keys.
"""
