class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m, n = len(board), len(board[0])
        if len(word) > m * n:
            return False

        # 1. Frequency check
        board_count = Counter(c for row in board for c in row)
        for c, need in Counter(word).items():
            if board_count[c] < need:
                return False

        # 2. Start from the rarer end of the word
        if board_count[word[0]] > board_count[word[-1]]:
            word = word[::-1]

        def dfs(i: int, j: int, k: int) -> bool:
            if board[i][j] != word[k]:
                return False
            if k == len(word) - 1:
                return True

            tmp = board[i][j]
            board[i][j] = '#'  # mark visited

            for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= x < m and 0 <= y < n and board[x][y] != '#' and dfs(x, y, k + 1):
                    board[i][j] = tmp
                    return True

            board[i][j] = tmp  # backtrack
            return False

        # 3. DFS from every cell
        return any(dfs(i, j, 0) for i in range(m) for j in range(n))