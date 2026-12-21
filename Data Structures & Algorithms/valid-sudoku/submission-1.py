class Solution:
    # TC: O(9^2) = O(1) since board size is fixed
    # SC: O(9^2) = O(1) since board size is fixed
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set) # squares key = (row // 3, col // 3)

        for r in range(9):
            for c in range(9):
                val = board[r][c]

                if val == '.':
                    continue

                squareIdx = (r // 3, c // 3)
                if (val in rows[r] or
                    val in cols[c] or
                    val in squares[squareIdx]):
                    return False

                rows[r].add(val)
                cols[c].add(val)
                squares[squareIdx].add(val)

        return True
        