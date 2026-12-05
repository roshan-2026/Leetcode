class Solution:
    def reverseWords(self, s: str) -> str:
        li = []
        ch = ""
        for i in range(len(s)-1,-1,-1):
            if s[i] == " ":
                if ch:
                    li.append(ch[::-1])
                    ch = ""
            else:
                ch +=s[i]

        if ch:
            li.append(ch[::-1])
        return " ".join(li)
