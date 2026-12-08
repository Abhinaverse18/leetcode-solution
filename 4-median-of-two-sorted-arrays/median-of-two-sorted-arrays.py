from typing import List

class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # Binary search on the smaller array
        if len(nums1) > len(nums2):
            return self.findMedianSortedArrays(nums2, nums1)

        n, m = len(nums1), len(nums2)
        left_size = (n + m + 1) // 2

        low, high = 0, n

        while low <= high:
            cut1 = (low + high) // 2
            cut2 = left_size - cut1

            left1 = float('-inf') if cut1 == 0 else nums1[cut1 - 1]
            right1 = float('inf') if cut1 == n else nums1[cut1]
            left2 = float('-inf') if cut2 == 0 else nums2[cut2 - 1]
            right2 = float('inf') if cut2 == m else nums2[cut2]

            if left1 <= right2 and left2 <= right1:
                if (n + m) % 2 == 1:
                    return float(max(left1, left2))
                return (max(left1, left2) + min(right1, right2)) / 2
            elif left1 > right2:
                high = cut1 - 1
            else:
                low = cut1 + 1

        return 0.0