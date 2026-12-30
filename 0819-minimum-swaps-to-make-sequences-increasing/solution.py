class Solution:
    def minSwap(self, nums1: list[int], nums2: list[int]) -> int:
        keep = 0
        swap = 1

        for i in range(1, len(nums1)):
            prev_keep = keep
            prev_swap = swap

            keep = float('inf')
            swap = float('inf')


            if  nums1[i-1] < nums1[i] and nums2[i-1] < nums2[i] :
                keep = min(keep, prev_keep)
                swap = min(swap, prev_swap + 1)

            if nums1[i-1] < nums2[i] and nums2[i-1] < nums1[i] :
                keep = min(keep, prev_swap)
                swap = min(swap, prev_keep + 1)

        return min(keep, swap)
