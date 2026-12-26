# ==========================================================
# 1929. Concatenation of Array
# Difficulty : Easy
# Language   : Python
# Solution   : #2
# Runtime    : 2 ms (Beats 11%)
# Memory     : 19.2 MB (Beats 69%)
# Link       : https://leetcode.com/problems/concatenation-of-array/
# ==========================================================

class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        ans=[]
        for i in  range(2):

            for n in nums:
                ans.append(n)
        return ans