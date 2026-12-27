class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        def box_index(row: int, col: int):
            return (row // 3) * 3 + (col // 3)


    # Fill the empty cells one by one using backtracking.
        def solve(
            blank_index: int,
            board: List[List[str]],
            blanks: List[Tuple[int, int]],
            row_mask: List[int],
            col_mask: List[int],
            box_mask: List[int]
        ) -> bool:

            # Base case:
            # All empty cells have been filled successfully.
            if blank_index == len(blanks):
                return True


            # Get the current empty cell.
            row, col = blanks[blank_index]
            box = box_index(row, col)


            # Try every digit from 1 to 9.
            for digit in range(1, 10):

                # Represent the digit using a single bit.
                bit = 1 << digit


                # Skip the digit if it is already used
                # in the current row, column, or 3x3 box.
                if (
                    row_mask[row] & bit or
                    col_mask[col] & bit or
                    box_mask[box] & bit
                ):
                    continue


                # Choose:
                # Place the digit in the current empty cell.
                board[row][col] = str(digit)

                # Mark the digit as used in the row,
                # column, and corresponding 3x3 box.
                row_mask[row] |= bit
                col_mask[col] |= bit
                box_mask[box] |= bit


                # Explore:
                # Try to solve the remaining empty cells.
                if solve(
                    blank_index + 1,
                    board,
                    blanks,
                    row_mask,
                    col_mask,
                    box_mask
                ):
                    return True


                # Backtrack:
                # The chosen digit did not lead to a solution,
                # so restore the cell and remove the digit
                # from the corresponding masks.
                board[row][col] = "."
                row_mask[row] ^= bit
                col_mask[col] ^= bit
                box_mask[box] ^= bit


            # No digit can produce a valid solution
            # for the current empty cell.
            return False


    # Solve the Sudoku board in-place.
   

        # Store the coordinates of all empty cells.
        blanks: List[Tuple[int, int]] = []

        # Bit masks for digits already used in each row,
        # column, and 3x3 box.
        row_mask = [0] * 9
        col_mask = [0] * 9
        box_mask = [0] * 9


        # Scan the board once to initialize all masks
        # and collect the empty cells.
        for row in range(9):
            for col in range(9):

                # Store empty cells for backtracking.
                if board[row][col] == ".":
                    blanks.append((row, col))

                else:
                    # Convert the character into its numeric digit.
                    digit = ord(board[row][col]) - ord("0")

                    # Create the bit corresponding to this digit.
                    bit = 1 << digit

                    # Find the corresponding 3x3 box.
                    box = box_index(row, col)

                    # Mark the digit as already used.
                    row_mask[row] |= bit
                    col_mask[col] |= bit
                    box_mask[box] |= bit


        # Start filling the empty cells from the first one.
        solve(
            0,
            board,
            blanks,
            row_mask,
            col_mask,
            box_mask
        )

        