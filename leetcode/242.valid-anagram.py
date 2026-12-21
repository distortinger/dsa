#!/usr/bin/env python3

#
# @lc app=leetcode id=242 lang=python3
#
# [242] Valid Anagram
#

# @lc code=start
class Solution:
    @staticmethod
    def count_chars(s: str) -> dict[str, int]:
        register = {}
        for char in s:
            if char in register:
                register[char] += 1
            else:
                register[char] = 1
        return register

    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        register_s = self.count_chars(s)
        register_t = self.count_chars(t)

        return register_s == register_t


# @lc code=end
