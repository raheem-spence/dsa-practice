class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        # given: a m x n matrix of integers 'matrix'
        # goal: return a list of all elements within the matrix in spiral order
        # time: O(m * n), every number number in the grid gets appended once
        # space: O(1), the variables are constant

        top = 0
        bottom = len(matrix) - 1
        left = 0 
        right = len(matrix[0]) - 1

        res = []

        while top <= bottom and left <= right:
            for num in range(left, right + 1):
                res.append(matrix[top][num])
            
            top += 1

            for num in range(top, bottom + 1):
                res.append(matrix[num][right])
    
            right -= 1

            if top <= bottom:
                for num in range(right, left - 1, -1):
                    res.append(matrix[bottom][num])
                
                bottom -= 1

            if left <= right:

                for num in range(bottom, top - 1, - 1):
                    res.append(matrix[num][left])
                
                left += 1

        return res



