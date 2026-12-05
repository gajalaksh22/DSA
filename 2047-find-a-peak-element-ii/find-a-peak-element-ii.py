class Solution:
    def findPeakGrid(self, mat: list[list[int]]) -> list[int]:
        rows: int = len(mat)
        cols: int = len(mat[0])
        low: int = 0
        high: int = rows - 1

        while low < high:
            # Pick the middle row of the current search space.
            mid: int = low + (high - low) // 2

            # This stores the column of the largest value in the middle row.
            best_col: int = 0
            for col in range(1, cols):
                # Keep the column where the current row has its maximum value.
                if mat[mid][col] > mat[mid][best_col]:
                    best_col = col

            # Move upward if the current row already beats the row below here.
            if mat[mid][best_col] > mat[mid + 1][best_col]:
                high = mid
            else:
                # Move downward because a larger value exists below in this column.
                low = mid + 1

        # Find the largest element again in the final answer row.
        best_col: int = 0
        for col in range(1, cols):
            # Keep the column where the final row has its maximum value.
            if mat[low][col] > mat[low][best_col]:
                best_col = col

        return [low, best_col]
