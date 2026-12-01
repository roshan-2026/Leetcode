class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def gcd(x,y):
            while y:
                x,y = y,x%y
            return x
        def lcm(x,y):
            return x*y//gcd(x,y)
        
        lcm_ab = lcm(a,b)
        lcm_bc = lcm(b,c)
        lcm_ca = lcm(c,a)
        lcm_abc = lcm(lcm_ab,c)

        def len_ugly(x):
            return x//a + x//b + x//c - x//lcm_ab - x//lcm_bc - x//lcm_ca + x//lcm_abc
        
        left,right = 1,2*10**9
        while left<right:
            mid = left+(right-left)//2
            if len_ugly(mid)>=n:
                right = mid
            else:
                left = mid+1
        return left
