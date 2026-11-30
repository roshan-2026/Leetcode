class Solution:
    def maxLength(self, nums: List[int]) -> int:
        prod = 1
        for i in nums:
            prod*=i
        
        def gcd(a,b):
            while b:
                a,b = b,a%b
            return a
        def get_gcd(nums):
            if not nums:
                return 0
            gcd_now = nums[0]
            for i in nums[1:]:
                gcd_now = gcd(gcd_now,i)
                if gcd_now == 1:
                    return 1
            return gcd_now
        # gcd_final = get_gcd(nums)

        def lcm(a,b):
            return a*b//gcd(a,b)
        def get_lcm(nums):
            lcm_now = nums[0]
            for i in nums[1:]:
                lcm_now = lcm(lcm_now,i)
                if lcm_now == 0:
                    return 0
            return lcm
        # lcm_final = get_lcm(nums)
        
        n = len(nums)
        max_l = 2
        for i in range(n):
            now_prod = nums[i]
            now_gcd = nums[i]
            now_lcm = nums[i]

            for j in range(i+1,n):
                now_prod *= nums[j]
                now_gcd = gcd(now_gcd, nums[j])
                now_lcm = lcm(now_lcm, nums[j])

                if now_prod == now_lcm * now_gcd:
                    max_l = max(max_l,j-i+1)
        return max_l
