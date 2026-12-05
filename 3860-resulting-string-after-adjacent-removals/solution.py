class Solution:
    def resultingString(self, s: str) -> str:

        if len(s)<=1:
            return s
        
        char = {"a":0,"b":1,"c":2,"d":3,"e":4,"f":5,"g":6,"h":7,"i":8,"j":9,"k":10,"l":11,"m":12,"n":13,"o":14,"p":15,"q":16,"r":17,"s":18,"t":19,"u":20,"v":21,"w":22,"x":23,"y":24,"z":25}

        li = []

        for ch in s:
            if li:
                diff = abs(char[li[-1]] - char[ch])
                if diff == 1 or diff == 25:
                    li.pop()
                    continue
            li.append(ch)

        return "".join(li)
