class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        substring = ""
        exists = set()

        for i, char in enumerate(s):
            # print(char)
            substring += char
            # print(substring)
            if char not in exists:
                exists.add(char)
            else:
                repeatIdx = substring.index(char)
                substring = substring[repeatIdx + 1:]
            longest = max(longest, len(substring))
        
        longest = max(longest, len(substring))
        return longest