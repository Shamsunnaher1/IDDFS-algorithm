class IterativeDeepening:
    def __init__(self, max_limit=50):
        self.stack = []
        self.depth = 0
        self.maxDepth = 0
        self.goalFound = False
        self.traversal = []
        self.path = []
        self.max_limit = max_limit

    def is_valid(self, x, y, grid, visited):
        rows = len(grid)
        cols = len(grid[0])
        return 0 <= x < rows and 0 <= y < cols and grid[x][y] == 0 and visited[x][y] == 0

    def depthLimitedSearch(self, grid, source, goal, visited):
        x, y = source
        tx, ty = goal
        self.stack.append((x, y))
        visited[x][y] = 1
        self.traversal.append((x, y))

        if (x, y) == (tx, ty):
            self.goalFound = True
            self.path.append((x, y))
            return True

        if self.depth == self.maxDepth:
            self.stack.pop()
            return False

        self.depth += 1
        directions = [(-1,0), (1,0), (0,-1), (0,1)]

        for dx, dy in directions:
            nx = x + dx
            ny = y + dy
            if self.is_valid(nx, ny, grid, visited):
                if self.depthLimitedSearch(grid, (nx, ny), goal, visited):
                    self.path.append((x, y))
                    return True

        self.depth -= 1
        self.stack.pop()
        return False

    def iterativeDeepening(self, grid, start, goal):
        while not self.goalFound and self.maxDepth <= self.max_limit:
            visited = [[0] * len(grid[0]) for _ in range(len(grid))]
            self.stack = []
            self.traversal = []
            self.depth = 0
            self.depthLimitedSearch(grid, start, goal, visited)

            if self.goalFound:
                print("\nGoal Found at depth", self.maxDepth, "using IDDFS")
                print("Traversal Order:", self.path[::-1])
                return

            self.maxDepth += 1

        if not self.goalFound:
            print(f"Path not found within depth limit {self.max_limit} using IDDFS")

file = open("input.txt", "r")
line = file.readline().strip().split()
rows = int(line[0])
cols = int(line[1])

grid = []
for _ in range(rows):
    row = list(map(int, file.readline().strip().split()))
    grid.append(row)

start_line = file.readline().strip().split()
sx = int(start_line[0])
sy = int(start_line[1])

goal_line = file.readline().strip().split()
tx = int(goal_line[0])
ty = int(goal_line[1])

file.close()

obj = IterativeDeepening(max_limit=6)
obj.iterativeDeepening(grid, (sx, sy), (tx, ty))
