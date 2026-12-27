class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        L = (len(nums1) + len(nums2))//2
        self.a, self.b = nums1, nums2
        if (len(nums1) + len(nums2)) % 2:
            return self.solve(0, len(nums1)-1, 0, len(nums2)-1, L)
        else:
            return  (self.solve(0, len(nums1)-1, 0, len(nums2)-1, L) + self.solve(0, len(nums1)-1, 0, len(nums2)-1, L-1))/2.0
        
    def solve(self, a_start, a_end, b_start, b_end, k):
        if a_start > a_end:
            return self.b[k - a_start]
        if b_start > b_end:
            return self.a[k - b_start]
        ia, ib = (a_end + a_start)//2, (b_end + b_start)//2 # 2, 1 // 만약 k=4면
        ma, mb = self.a[ia], self.b[ib]
        if ia + ib < k:
            if ma < mb:
                return self.solve(ia+1, a_end, b_start, b_end, k)
            else:
                return self.solve(a_start, a_end, ib+1, b_end, k)
        else:
            if ma < mb:
                return self.solve(a_start, a_end, b_start, ib-1, k)
            else:
                return self.solve(a_start, ia-1, b_start, b_end, k)