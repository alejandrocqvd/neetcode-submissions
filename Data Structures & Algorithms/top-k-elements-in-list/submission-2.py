class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hm = defaultdict(int)
        for n in nums:
            if n in hm:
                hm[n] += 1
            else:
                hm[n] = 1

        freq = [[] for i in range(len(nums) + 1)]
        for n, c in hm.items():
            freq[c].append(n)

        res = []
        x = 0
        for i in range(len(freq) - 1, 0, -1):
            for j in freq[i]:
                res.append(j)
                if len(res) == k:
                    return res
        