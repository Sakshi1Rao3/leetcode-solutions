# ==========================================================
# 49. Group Anagrams
# Difficulty : Medium
# Language   : Python
# Solution   : #1
# Runtime    : 18 ms (Beats 27%)
# Memory     : 23.9 MB (Beats 27%)
# Link       : https://leetcode.com/problems/group-anagrams/
# ==========================================================

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        res=defaultdict(list) #Mapping to lost of anagrams
        for s in strs:
            count=[0] * 26

            for c in s:
                count[ord(c)-ord("a")] +=1
            res[tuple(count)].append(s)
        return list( res.values())
        