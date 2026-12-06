class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        substring = ""
        exists = set()

        l, r = 0, 0
        while r < len(s):
            char = s[r]
            # print(char)
            # print(exists)

            while char in exists:
                tempChar = s[l]
                exists.remove(tempChar)
                l += 1

            exists.add(char)
            longest = max(longest, r - l + 1)
            # print(longest, ":", r - l)
            r += 1

        longest = max(longest, r - l)

        return longest