class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2
        if len(A) > len(B):
            A, B = B, A
        m, n = len(A), len(B)
        half = (m + n + 1) // 2
        lo, hi = 0, m
        while lo <= hi:
            i = (lo + hi) // 2
            j = half - i
            Al = A[i-1] if i > 0 else float('-inf')
            Ar = A[i] if i < m else float('inf')
            Bl = B[j-1] if j > 0 else float('-inf')
            Br = B[j] if j < n else float('inf')
            if Al <= Br and Bl <= Ar:
                if (m + n) % 2:
                    return float(max(Al, Bl))
                return (max(Al, Bl) + min(Ar, Br)) / 2
            if Al > Br:
                hi = i - 1
            else:
                lo = i + 1
