class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramMap = defaultdict(list)

        for i, s in enumerate(strs):
            key = sorted(s)

            anagramMap[str(key)].append(s)

        return list(anagramMap.values())