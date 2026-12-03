class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        n = len(nums)
        map = {}
        for i in range(0,n):
            if nums[i] not in map:
                map[nums[i]] = map.get(nums[i],0)+1
            else:
                return True
        return False