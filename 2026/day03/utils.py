class Solver:
    def __init__(self, lines):
        self.grid = lines

    def SolvePart1(self):
        num_squares = 0
        M, N = len(self.grid), len(self.grid[0])
        for i in range(M):
            for j in range(N):
                if self.grid[i][j] == ".":
                    continue
                for side_length in range(2, max(M, N) + 1):
                    d = side_length - 1
                    if i + d >= M or j + d >= N:
                        break
                    if (
                        self.grid[i][j + d] == "#"
                        and self.grid[i + d][j] == "#"
                        and self.grid[i + d][j + d] == "#"
                    ):
                        num_squares += 1
        return num_squares

    def SolvePart2(self):
        num_squares = 0
        M, N = len(self.grid), len(self.grid[0])
        for i in range(M):
            for j in range(N):
                for side_length in range(2, max(M, N) + 1):
                    d = side_length - 1
                    for tilt in range(d):
                        if (
                            j + tilt < N
                            and i + tilt < M
                            and j + d < N
                            and 0 <= i + d - tilt < M
                            and i + d < M
                            and 0 <= j + d - tilt < N
                        ):
                            if (
                                self.grid[i][j + tilt] == "#"
                                and self.grid[i + tilt][j + d] == "#"
                                and self.grid[i + d - tilt][j] == "#"
                                and self.grid[i + d][j + d - tilt] == "#"
                            ):
                                num_squares += 1
        return num_squares
