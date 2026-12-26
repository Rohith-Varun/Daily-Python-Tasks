class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        state = [False] * 101
        for b in bulbs:
            state[b] = not state[b]
        return [i for i, on in enumerate(state) if on]
