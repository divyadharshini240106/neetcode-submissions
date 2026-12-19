class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict
        result = defaultdict(list)

        for word in strs:
            key = ''.join(sorted(word))
            result[key].append(word)
        return list(result.values())
        