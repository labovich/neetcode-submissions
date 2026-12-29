class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}

        for w in strs:
            w_sort = "".join(sorted(w))
            if w_sort in result:
                result[w_sort].append(w)
            else:
                result[w_sort] = [w]

        return [l for l in result.values()]

        