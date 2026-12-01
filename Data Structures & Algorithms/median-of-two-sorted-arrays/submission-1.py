class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m, n = len(nums1), len(nums2)
        leftsize = (m+n+1)//2

        l, r = 0, m

        while l<=r:
            i = (l+r)//2
            j = leftsize - i

            A = nums1[i-1] if i > 0 else float("-inf")
            B = nums1[i] if i < m else float("inf")
            C = nums2[j-1] if j > 0 else float("-inf")
            D = nums2[j] if j < n else float("inf")

            if A<=D and C<=B:
                if (m+n)%2 == 0:
                    return (max(A, C)+min(B, D))/2
                else:
                    return max(A, C)
            elif A > D:
                r = i-1
            else:
                l = i+1
