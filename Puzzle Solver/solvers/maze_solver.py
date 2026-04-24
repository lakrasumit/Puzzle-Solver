from collections import deque

def solve_maze(grid, start, end):
    rows, cols = len(grid), len(grid[0])
    queue = deque([(start, [start])])
    visited = set()

    directions = [(1,0),(-1,0),(0,1),(0,-1)]

    while queue:
        (x,y), path = queue.popleft()
        if (x,y) == end:
            return path

        for dx, dy in directions:
            nx, ny = x+dx, y+dy
            if 0<=nx<rows and 0<=ny<cols and grid[nx][ny]==0 and (nx,ny) not in visited:
                visited.add((nx,ny))
                queue.append(((nx,ny), path+[(nx,ny)]))
    return []
