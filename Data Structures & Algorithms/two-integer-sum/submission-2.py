class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}

        for i in range(len(nums)):
            value = map.get(nums[i], [])
            value.append(i)
            map[nums[i]] = value

        for i in range(len(nums)):
            r = target - nums[i]

            if r in map:
                for j in map[r]:
                    if j == i:
                        continue
                    return [i, j]

        