class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False
        l = 0
        h = len(matrix)-1
        n = -1
        while l<=h:
            m = (l+h)//2
            if matrix[m][0] <= target:
                n = m
                l = m+1
            else:
                h = m-1
        
        if n == -1:
            return False

        l = 0
        h = len(matrix[n]) - 1
        while l<=h:
            m = int((l+h)/2)
            if matrix[n][m] == target:
                return True
            elif matrix[n][m] > target:
                h = m-1
            else:
                l = m+1
        return False