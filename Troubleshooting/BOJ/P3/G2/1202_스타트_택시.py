# 261125. 스타트 택시. G2
# 1차 시도: FAIL(60분) + 힌트 참조 10분 PASS
# 1202 복습 필요

"""
목표: 스타트 택시는 손님을 도착지로 데려다 줄 때마다 연료가 충전된다
    1. M명의 승객을 태우는 것이 목표
    2. N x N 크기의 격자에서 운행
    3. 상하좌우로 이동, 최단거리로 이동
    4. 각 칸은 비어 있거나 벽이 놓여있음
    5. 합승은 불가함
    6. 현재 위치에서 최단거리가 가장 짧은 승객을 선택함
    7. 거리가 같다면 행, 열 순으로 가장 작은 승객을 선택함
    8. 승객을 목적지로 이동시키면 승객을 이동시킨 양의 두 배가 충전됨
    9. 이동 도중 연료가 바닥나면 그 즉시 업무를 종료한다. 
    10. 모든 업무를 마치고 남은 연료의 양을 출력하라.
    11. 업무 마무리 못하면 결과는 -1이다.
핵심로직: BFS
    1. 주어진 input 값을 보니, 한 개의 grid로 통일하는게 좋다는 생각이 들었다.
    2. 손님의 숫자는 2부터 시작하자. 1은 벽을 의미하니까.
    3. 택시는 초기값 (r, c)부터 출발한다.
    4. BFS를 돌려서 (거리, 행, 열) 순으로 손님들을 리스트에 넣는다
    5. 거리가 연료보다 작으면 연료 갱신, 위치 갱신
    6. 목적지로 출발한다. 이 때도 BFS
"""

from collections import deque


def start_bfs(r, c, fuel):

    q = deque([(r, c, 0)])
    visited = [[False] * N for _ in range(N)]
    visited[r][c] = True

    customer = []

    while q:
        cr, cc, dist = q.popleft()

        if dist > fuel:
            break

        if customer and dist > customer[0][0]:
            break

        if grid[cr][cc] >= 2:
            customer.append((dist, cr, cc, grid[cr][cc]))
            continue

        for d in range(4):
            nr = cr + dr[d]
            nc = cc + dc[d]

            if not (0 <= nr < N and 0 <= nc < N):
                continue

            if grid[nr][nc] == 1:
                continue

            if visited[nr][nc]:
                continue

            visited[nr][nc] = True
            q.append((nr, nc, dist + 1))

    if not customer:
        return 0, 0, -1, None

    dist, nr, nc, idx = min(customer)
    grid[nr][nc] = 0

    return nr, nc, fuel - dist, idx

def end_bfs(r, c, fuel, target):

    q = deque([(r, c, 0)])
    visited = [[False] * N for _ in range(N)]
    visited[r][c] = True

    while q:
        cr, cc, dist = q.popleft()

        if dist > fuel:
            break

        if (cr, cc) == target:
            return cr, cc, fuel + dist

        for d in range(4):
            nr = cr + dr[d]
            nc = cc + dc[d]

            if not (0 <= nr < N and 0 <= nc < N):
                continue

            if grid[nr][nc] == 1 or visited[nr][nc]:
                continue

            visited[nr][nc] = True
            q.append((nr, nc, dist + 1))

    return (0, 0, -1)


dr = [1, -1, 0, 0]
dc= [0, 0, 1, -1]

N, M, fuel = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(N)]
r, c = map(int, input().split())
r, c = r - 1, c - 1

# 데이터 전처리 작업 / grid로 통일

destination = {}

for i in range(2, M + 2):
    sr, sc, ar, ac = map(int, input().split())

    grid[sr - 1][sc - 1] = i
    destination[i] = (ar - 1, ac - 1)

for _ in range(M):
    r, c, fuel, current = start_bfs(r, c, fuel)

    if fuel == -1:
        break

    target = destination[current]

    r, c, fuel = end_bfs(r, c, fuel, target)

    if fuel == -1:
        break

print(fuel)