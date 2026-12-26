# ==========================================================
# 1929. Concatenation of Array
# Difficulty : Easy
# Language   : Python
# Solution   : #3
# Runtime    : 0 ms (Beats 100%)
# Memory     : 19.4 MB (Beats 12%)
# Link       : https://leetcode.com/problems/concatenation-of-array/
# ==========================================================

class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        ans=[]
        for i in  range(2):

            for n in nums:
                ans.append(n)
        return ans