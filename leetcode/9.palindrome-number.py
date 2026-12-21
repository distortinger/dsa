#!/usr/bin/env python3

#
# @lc app=leetcode id=9 lang=python3
#
# [9] Palindrome Number
#

# @lc code=start
class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        original = x
        reversed_number = 0

        while x > 0:
            last_digit = x % 10
            reversed_number = reversed_number * 10 + last_digit
            x //= 10

        return original == reversed_number


# @lc code=end
