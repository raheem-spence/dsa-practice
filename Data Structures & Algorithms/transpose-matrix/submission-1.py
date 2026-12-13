class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        # given: 2D integer array matrix
        # goal: return the transpose(means rows becomes columns) of matrix
        # time: O(n * m)
        # space: O(n * m)
        
        rows = len(matrix)
        cols = len(matrix[0])
        res = [[0] * rows for _ in range(cols)]

        for row in range(len(matrix)):
           for col in range(cols):
            res[col][row] = matrix[row][col]
        return res
