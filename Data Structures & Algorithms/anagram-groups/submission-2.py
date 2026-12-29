from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)

        for w in strs:
            key = [0] * 26
            for i in w:
                key[ord(i) - ord("a")] += 1
            result[tuple(key)].append(w)

        return list(result.values())

        