class Solution:
    # TC: O(nklogk)
    # SC: O(n)
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramMap = defaultdict(list)

        for i, s in enumerate(strs):
            # key = sorted(s)

            key = [0] * 26
            for c in s:
                key[ord(c) - ord('a')] += 1

            anagramMap[tuple(key)].append(s)

        return list(anagramMap.values())