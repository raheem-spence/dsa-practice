class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        # given: m x n matrix of integers 'matrix'
        # goal: if an element is 0 sets its entire row and column to 0s, the matrix must be updated in-place
        # approach: use hashsets one to store row numbers that contain 0s and one that stores column numbers that contain 0s
        # - loop over each element and check if the current elements position is in a row/column that contains zeros, if so set it the element to 0
        # time: O(m x n), every cell is visited once
        # space: O(m x n), the sets can grow depending on the size of the matrix


        row_zeros = set()
        col_zeros = set()

        # loop over matrix and fill sets
        for row in range(len(matrix)):
            for col in range(len(matrix[0])):
                if matrix[row][col] == 0:
                    row_zeros.add(row)
                    col_zeros.add(col)

        # loop over matrix again to set matrix to zeros where necessary
        for row in range(len(matrix)):
            for col in range(len(matrix[0])):
                if row in row_zeros or col in col_zeros:
                    matrix[row][col] = 0
     