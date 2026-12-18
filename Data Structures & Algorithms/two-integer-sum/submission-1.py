class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        s = 0
        f = s + 1
        
        while s < len(nums):
            if nums[s] + nums[f] == target:
                return [s, f]
            
            if f == len(nums) - 1:
                s += 1
                if s == len(nums) - 1:
                    return
                f = s + 1
            else:
                f += 1
        