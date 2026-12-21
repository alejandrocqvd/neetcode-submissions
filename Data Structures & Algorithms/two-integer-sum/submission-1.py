class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hm = {}

        for idx, num in enumerate(nums):
            rem = target - num
            if rem in hm:
                return [hm.get(rem), idx]
            hm[num] = idx
        