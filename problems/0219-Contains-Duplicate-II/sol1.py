# ==========================================================
# 219. Contains Duplicate II
# Difficulty : Easy
# Language   : Python
# Solution   : #1
# Runtime    : 56 ms (Beats 48%)
# Memory     : 36.4 MB (Beats 69%)
# Link       : https://leetcode.com/problems/contains-duplicate-ii/
# ==========================================================

class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        window=set()
        L=0

        for R in range(len(nums)):
            if R-L >k:
                window.remove(nums[L])
                L+=1
            if nums[R] in window:
                return True
            window.add(nums[R])
        return False
        