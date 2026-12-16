from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left[i]: length of longest non-decreasing subarray ending at index i
        left = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # right[i]: length of longest non-decreasing subarray starting at index i
        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # Baseline: longest non-decreasing subarray with 0 replacements
        ans = max(left)

        # Try replacing each index i
        for i in range(n):
            a = left[i - 1] if i > 0 else 0
            b = right[i + 1] if i + 1 < n else 0

            if i > 0 and i + 1 < n and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, a + b + 1)
            else:
                ans = max(ans, max(a, b) + 1)

        return ans
