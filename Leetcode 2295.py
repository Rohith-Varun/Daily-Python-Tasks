class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {val: idx for idx, val in enumerate(nums)}
        pop = pos.pop
        set_pos = pos.__setitem__
        for old_val, new_val in operations:
            idx = pop(old_val)
            nums[idx] = new_val
            set_pos(new_val, idx)
        return nums
