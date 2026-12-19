class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        def dfs(row,col,word_index,board,word):
            if word_index == len(word):
                return True
            rows = len(board)
            cols = len(board[0])
            if row<0 or row>=rows or col<0 or col>=cols:
                return False
            if board[row][col] != word[word_index]:
                return False
            saved = board[row][col]
            board[row][col] ='#'
            found = (
            dfs(row + 1, col, word_index + 1, board, word) or
            dfs(row - 1, col, word_index + 1, board, word) or
            dfs(row, col + 1, word_index + 1, board, word) or
            dfs(row, col - 1, word_index + 1, board, word)
            )
            board[row][col] = saved

            return found
        rows = len(board)
        cols = len(board[0])

        # Try every cell as the starting point of the word.
        for row in range(rows):
            for col in range(cols):

                # If a complete path is found from this cell,
                # the word exists in the board.
                if dfs(row, col, 0, board, word):
                    return True

        # No valid path was found from any starting cell.
        return False