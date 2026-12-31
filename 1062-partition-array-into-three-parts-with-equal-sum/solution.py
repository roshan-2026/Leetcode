class Solution:
    def canThreePartsEqualSum(self, arr: list[int]) -> bool:
        total = sum(arr)

        if total % 3 != 0:
            return False

        target = total // 3
        s = 0
        parts = 0

        for i in range(len(arr)):
            s += arr[i]

            if s == target:
                parts += 1
                s = 0

                if parts == 2 and i < len(arr) - 1:
                    return True

        return False
