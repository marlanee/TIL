# 261124. 아기 상어 G3
# 1차 시도: FAIL(40분) + 힌트 참조 20분 PASS
# 12. 1. 복습 필요

"""
목표: N x N 공간이 있다
    1. 물고기 M마리, 아기 상어 1마리가 있다
    2. 아기 상어는 자기보다 작은 물고기만 먹을 수 있다
    3. 아기 상어는 자기보다 큰 물고기가 있는 칸은 지나갈 수 없다
    4. 같은 크기면 지나갈수만 있다.
    5. 아기 상어는 가장 가까운 물고기를 먹으러 간다
        1. 만약 거리가 같은 물고기가 여러마리면, 가장 위에 있는 물고기를 먹는다
        2. 그 중에서도 같은 거리면, 왼쪽에 있는 물고기를 먹는다.
    6. 아기 상어는 자신의 크기와 같은 수의 물고기를 먹으면 크기가 1 증가한다.
    7. 먹을 수 있는 모든 물고기를 먹을때까지 걸리는 시간을 구하라
핵심로직: N 크기가 20 이하이므로 뭘 써도 되긴 하겠다.
    1. Multi-source BFS 좋아보인다. / 구현이 힘들다. 기각
    2. DFS로 풀자. 가장 가까운 물고기 찾기.
    3. 상어보다 작은 물고기만 찾기. 가장 위, 좌측에 있는 물고기로 갱신하기
"""
from collections import deque

def bfs(r, c, size):
    visited = [[False] * N for _ in range(N)]
    visited[r][c] = True

    q = deque([(r, c, 0)])

    fish = []

    while q:
        cr, cc, dist = q.popleft()

        for d in range(4):
            nr = cr + dr[d]
            nc = cc + dc[d]

            if not (0 <= nr < N and 0 <= nc < N):
                continue

            if visited[nr][nc]:
                continue

            if grid[nr][nc] > size:
                continue

            visited[nr][nc] = True
            q.append((nr, nc, dist + 1))

            if 0 < grid[nr][nc] < size:
                fish.append((dist + 1, nr, nc))

    if not fish:
        return None

    return min(fish)



dr = [1, -1, 0, 0]
dc = [0, 0, 1, -1]

N = int(input())
grid = [list(map(int ,input().split())) for _ in range(N)]

for i in range(N):
    for j in range(N):
        if grid[i][j] == 9:
            r, c = i, j
            grid[i][j] = 0
            break

time = 0
shark = 2
count = 0

while True:
    result = bfs(r, c, shark)

    if result is None:
        break

    dist, r, c = result
    time += dist
    grid[r][c] = 0
    count += 1
    if count == shark:
        shark += 1
        count = 0

print(time)