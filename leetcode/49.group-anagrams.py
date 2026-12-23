#!/usr/bin/env python3
#
# @lc app=leetcode id=49 lang=python3
#
# [49] Group Anagrams
#

# @lc code=start
class Solution:
    def groupAnagrams(self, strs: list[str]):
        result = {}
        for word in strs:
            word_chars_sorted = "".join(sorted(word))
            if word_chars_sorted in result:
                result[word_chars_sorted].append(word)
            else:
                result[word_chars_sorted] = [
                    word,
                ]

        return list(result.values())


# @lc code=end
