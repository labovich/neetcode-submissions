from collections import defaultdict


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)

        for n in nums:
            count[n] += 1

        result = defaultdict(list)

        for key, value in count.items():
            result[value].append(key)
        
        r_list = sorted(list(result.keys()), reverse=True)
        return [j for i in r_list for j in result[i]][:k]

