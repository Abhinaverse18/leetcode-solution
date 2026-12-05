from typing import List

class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:
        
        
        
        row = [0] * 9
        col = [0] * 9
        box = [0] * 9
        empties = []

        def flip(r: int, c: int, d: int) -> None:
            bit = 1 << d
            row[r] ^= bit
            col[c] ^= bit
            box[(r // 3) * 3 + c // 3] ^= bit

        def dfs(cnt: int) -> bool:
            if cnt == len(empties):
                return True

            # pick the empty cell with the fewest candidates (MRV)
            best, best_mask, best_count = cnt, 0, 10
            for i in range(cnt, len(empties)):
                r, c = empties[i]
                mask = ~(row[r] | col[c] | box[(r // 3) * 3 + c // 3]) & 0x1FF
                k = bin(mask).count("1")
                if k < best_count:
                    best_count = k
                    best = i
                    best_mask = mask
                    if k <= 1:
                        break

            if best_count == 0:
                return False

            empties[cnt], empties[best] = empties[best], empties[cnt]
            r, c = empties[cnt]

            while best_mask:
                low = best_mask & -best_mask      # lowest set bit
                d = low.bit_length() - 1          # same as __builtin_ctz
                best_mask &= best_mask - 1
                flip(r, c, d)
                board[r][c] = str(d + 1)
                if dfs(cnt + 1):
                    return True
                flip(r, c, d)

            board[r][c] = "."
            empties[cnt], empties[best] = empties[best], empties[cnt]
            return False

        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    empties.append((r, c))
                else:
                    flip(r, c, int(board[r][c]) - 1)

        dfs(0)