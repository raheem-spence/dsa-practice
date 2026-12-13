class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # given: n x n matrix of integers
        # goal: rotate it by 90 degrees
        # approach: 
        # step 1: first pass switch every cell across the diagonal (transpose)
        # step 2: second pass

        for row in range(len(matrix)):
            for col in range(row + 1):
                matrix[row][col], matrix[col][row] = matrix[col][row], matrix[row][col]
        
        for row in range(len(matrix)):
            for col in range(len(matrix) // 2):
                matrix[row][col], matrix[row][len(matrix) - 1 - col] = matrix[row][len(matrix) - 1 - col], matrix[row][col]



        