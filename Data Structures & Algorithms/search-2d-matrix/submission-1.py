class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        minn = 0
        maxx = len(matrix) * len(matrix[0]) - 1

        while minn <= maxx:
            mid = int((minn + maxx) / 2)
            row = mid // len(matrix[0])
            column = mid % len(matrix[0])

            if target == matrix[row][column]:
                return True
            elif target < matrix[row][column]:
                maxx = mid - 1
            else:
                minn = mid + 1
        return False

        