class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0

        # Minimums contribution (strictly smaller on right, <= on left)
        stack = [-1]
        for i in range(n + 1):
            val = nums[i] if i < n else -10**18
            while len(stack) > 1 and nums[stack[-1]] >= val:
                mid = stack.pop()
                ans -= nums[mid] * (mid - stack[-1]) * (i - mid)
            stack.append(i)

        # Maximums contribution (strictly greater on right, >= on left)
        stack = [-1]
        for i in range(n + 1):
            val = nums[i] if i < n else 10**18
            while len(stack) > 1 and nums[stack[-1]] <= val:
                mid = stack.pop()
                ans += nums[mid] * (mid - stack[-1]) * (i - mid)
            stack.append(i)

        return ans
