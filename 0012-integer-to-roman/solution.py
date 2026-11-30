class Solution:
    def intToRoman(self, num: int) -> str:
        roman = ""
        s = str(num)
        n = len(s)
        if n==1:
            if num==9:
                roman+="IX"
            elif num==8:
                roman+="VIII"
            elif num==7:
                roman+="VII"
            elif num==6:
                roman+="VI"
            elif num==5:
                roman+="V"
            elif num==4:
                roman+="IV"
            else:
                roman+="I"*num
            return roman
        for i in range(n):
            if n==4:    
                if i==0:
                     roman+="M"*int(s[i])
                elif i==1:
                    if int(s[i])==9:
                        roman+="CM"
                    elif int(s[i])==8:
                        roman+="DCCC"
                    elif int(s[i])==7:
                        roman+="DCC"
                    elif int(s[i])==6:
                        roman+="DC"
                    elif int(s[i])==5:
                        roman+="D"
                    elif int(s[i])==4:
                        roman+="CD"
                    else:
                        roman+="C"*int(s[i])
                elif i==2:
                    if int(s[i])==9:
                        roman+="XC"
                    elif int(s[i])==8:
                        roman+="LXXX"
                    elif int(s[i])==7:
                        roman+="LXX"
                    elif int(s[i])==6:
                        roman+="LX"
                    elif int(s[i])==5:
                        roman+="L"
                    elif int(s[i])==4:
                        roman+="XL"
                    else:
                        roman+="X"*int(s[i])
                else:
                    if int(s[i])==9:
                        roman+="IX"
                    elif int(s[i])==8:
                        roman+="VIII"
                    elif int(s[i])==7:
                        roman+="VII"
                    elif int(s[i])==6:
                        roman+="VI"
                    elif int(s[i])==5:
                        roman+="V"
                    elif int(s[i])==4:
                        roman+="IV"
                    else:
                        roman+="I"*int(s[i])
            elif n==3:
                if i==0:
                    if int(s[i])==9:
                        roman+="CM"
                    elif int(s[i])==8:
                        roman+="DCCC"
                    elif int(s[i])==7:
                        roman+="DCC"
                    elif int(s[i])==6:
                        roman+="DC"
                    elif int(s[i])==5:
                        roman+="D"
                    elif int(s[i])==4:
                        roman+="CD"
                    else:
                        roman+="C"*int(s[i])
                elif i==1:
                    if int(s[i])==9:
                        roman+="XC"
                    elif int(s[i])==8:
                        roman+="LXXX"
                    elif int(s[i])==7:
                        roman+="LXX"
                    elif int(s[i])==6:
                        roman+="LX"
                    elif int(s[i])==5:
                        roman+="L"
                    elif int(s[i])==4:
                        roman+="XL"
                    else:
                        roman+="X"*int(s[i])
                else:
                    if int(s[i])==9:
                        roman+="IX"
                    elif int(s[i])==8:
                        roman+="VIII"
                    elif int(s[i])==7:
                        roman+="VII"
                    elif int(s[i])==6:
                        roman+="VI"
                    elif int(s[i])==5:
                        roman+="V"
                    elif int(s[i])==4:
                        roman+="IV"
                    else:
                        roman+="I"*int(s[i])
            elif n==2:
                if i==0:
                    if int(s[i])==9:
                        roman+="XC"
                    elif int(s[i])==8:
                        roman+="LXXX"
                    elif int(s[i])==7:
                        roman+="LXX"
                    elif int(s[i])==6:
                        roman+="LX"
                    elif int(s[i])==5:
                        roman+="L"
                    elif int(s[i])==4:
                        roman+="XL"
                    else:
                        roman+="X"*int(s[i])
                else:
                    if int(s[i])==9:
                        roman+="IX"
                    elif int(s[i])==8:
                        roman+="VIII"
                    elif int(s[i])==7:
                        roman+="VII"
                    elif int(s[i])==6:
                        roman+="VI"
                    elif int(s[i])==5:
                        roman+="V"
                    elif int(s[i])==4:
                        roman+="IV"
                    else:
                        roman+="I"*int(s[i])
            else:
                break
        return roman   
