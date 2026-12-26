class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on = set()
        for i in bulbs:
            if i not in on:
                on.add(i)
            else:
                on.remove(i)
        return sorted(on)
