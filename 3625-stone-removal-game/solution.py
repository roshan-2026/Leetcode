class Solution:
    def canAliceWin(self, n: int) -> bool:
        to_remove = 10
        alice = True
        while n>=to_remove:
            n-=to_remove
            to_remove-=1
            alice = not alice
        return not alice
