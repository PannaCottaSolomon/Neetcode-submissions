class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if len(nums) == 1:
            return 0 if nums[0] == target else -1
        
        start = 0
        end = len(nums) - 1

        while start < end: 
            mid = (start + end) // 2
            numMid = nums[mid]
            # print(mid)
            # print(numMid)
            if numMid < target:
                start = mid + 1
            elif numMid > target:
                end = mid - 1
            else:
                return mid

        if start == end and nums[start] == target:
            return start

        return -1