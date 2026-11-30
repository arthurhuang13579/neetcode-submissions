class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2
        if len(B) < len(A):
            A, B = B, A
        
        length = len(A) + len(B)
        half = length // 2

        left = 0
        right = len(A) - 1

        while True:
            pointA = (left + right) // 2
            pointB = half - pointA - 2

            leftA = A[pointA] if pointA >= 0 else float("-infinity")
            rightA = A[pointA + 1] if pointA + 1 < len(A) else float("infinity")
            leftB = B[pointB] if pointB >= 0 else float("-infinity")
            rightB = B[pointB + 1] if pointB + 1 < len(B) else float("infinity")

            if leftA <= rightB and leftB <= rightA:
                if length % 2 == 0:
                    return (max(leftA, leftB) + min(rightA, rightB)) / 2
                return min(rightA, rightB)
            elif leftA > rightB:
                right = pointA - 1
            else:
                left = pointA + 1