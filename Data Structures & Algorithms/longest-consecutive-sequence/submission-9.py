class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        numsUnique = list(set(nums))

        ans = 1
        temp = 1
        for num in nums:
            if num - 1 not in numsUnique:
                test = num
                while test + 1 in numsUnique:
                    numsUnique.remove(test + 1)
                    temp += 1
                    test += 1

            ans = max(ans, temp)

        return ans
