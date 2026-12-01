class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        numsUnique = list(set(nums))
        ans = 1

        for num in numsUnique:
            length = 1
            while num + 1 in numsUnique:
                length += 1
                num += 1
            ans = max(ans, length)

        return ans
