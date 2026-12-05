class Solution:
    def decryptMessage(self, s: str) -> str:
        li = s.split()
        decrypted = []
        for i in li:
            char,k = i.split("#")
            n = int(k)%26
            chars = ""
            for j in char:
                ch = (ord(j)-ord("a")-n) % 26
                chars += chr(ch + ord("a"))
            decrypted.append(chars)
        return " ".join(decrypted)
