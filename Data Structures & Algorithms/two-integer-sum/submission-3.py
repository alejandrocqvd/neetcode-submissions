class Solution:
    # TC: O(n)
    # SC: O(n)
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numMap = {}
        for i, n in enumerate(nums):
            goal = target - n

            if goal in numMap:
                return [numMap[goal], i]

            numMap[n] = i

        return [-1, -1]