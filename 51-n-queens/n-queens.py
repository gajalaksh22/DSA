class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        def backtrack(row,n,board,columns,main_diagonal,anti_diagonal,answer):
            if row == n:
                answer.append(["".join(row_value) for row_value in board])
                return
            for col in range(n):
                main_key = row + col
                anti_key = row - col + n-1
                if (
                    columns[col]
                    or main_diagonal[main_key]
                    or anti_diagonal[anti_key]

                ):
                    continue
                board[row][col] = "Q"

            # Mark the column and both diagonals as occupied.
                columns[col] = 1
                main_diagonal[main_key] = 1
                anti_diagonal[anti_key] = 1
                backtrack(
                row + 1,
                n,
                board,
                columns,
                main_diagonal,
                anti_diagonal,
                answer
            )

            
            
                board[row][col] = "."
                columns[col] = 0
                main_diagonal[main_key] = 0
                anti_diagonal[anti_key] = 0
        answer: List[List[str]] = []

        # Start with an empty n x n board.
        board = [
            ["." for col in range(n)]
            for row in range(n)
        ]

        # columns[col] is 1 when a queen occupies that column.
        columns = [0] * n

        # There are 2*n - 1 possible diagonals in each direction.
        main_diagonal = [0] * (2 * n - 1)
        anti_diagonal = [0] * (2 * n - 1)
        backtrack(
            0,
            n,
            board,
            columns,
            main_diagonal,
            anti_diagonal,
            answer
        )

        return answer