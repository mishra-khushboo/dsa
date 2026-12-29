class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        mp = {}
        
        for i in range(len(nums)):
            rem = target - nums[i]
            if rem in mp:
                return [i,mp[rem]]
            
            mp[nums[i]] = i
        