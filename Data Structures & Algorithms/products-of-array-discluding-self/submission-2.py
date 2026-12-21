class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [1] * n
        suffix = [1] * n

        # Fill out prefix array
        for i in range(1, n):
            prefix[i] = prefix[i - 1] * nums[i - 1]

        # Fill out suffix array
        for i in range (n - 2, -1, -1):
            suffix[i] = suffix[i + 1] * nums[i + 1]

        # Fill out result
        for i in range (n):
            prefix[i] = prefix[i] * suffix[i]

        return prefix

