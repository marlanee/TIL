# 261126. 파티. G3
# 1차 시도: FAIL(40분) / 힌트 참조 20분
# 구현은 성공했으나 시간복잡도가 너무 길었음 / 역방향 그래프를 만드는 게 핵심이었음.
# 1203 복습 필요

"""
목표: N개의 마을에 N명의 학생이 살고 있다.
    1. N명의 학생이 임의의 마을 X에 모여서 파티를 벌인다
    2. 마을 사이에는 M개의 단방향 도로가 있고, 길을 지나는데 일정한 시간이 소요된다
    3. 파티에 참석하기 위해 모든 학생들은 최단 경로로 이동한다
    4. 파티가 종료되면 최단 경로로 각자의 마을로 복귀한다
    5. 이 때, 가장 많은 시간을 소비하는 학생이 누구인지 구하라.
핵심 로직:
    1. 모든 지점으로부터 X까지의 최단 도착 시간, X부터 모든 지점까지의 최단 도착 시간의 합을 구해야 한다
    2. 그 중에서 최댓값을 구해야 한다
    3. 이 로직을 구현할 수 있는 알고리즘은? / 1. 다익스트라 2. 플로이드 워셜
    4. 다익스트라가 시간복잡도가 더 낮아 보인다.
    5. 다익스트라를 사용하기 위해서 데이터를 어떻게 전처리 해야되는가?
    6. 딕셔너리. 시작점을 key값으로 두고, [(끝점, 비용)]을 value로 둔다.
    7. dist 리스트에는 크기가 N이며 시작 마을은 비용이 0이다.
    8. 완료되면 X에서 역으로 시작 마을까지의 다익스트라 값을 찾는다.
    9. cost 리스트에는 왕복 비용을 담는다.
    10. max(cost)값을 출력하면 되겠다.

"""

from heapq import heappop, heappush

def dijkstra(start_point, road):
    dist = [float('inf')] * (N + 1)
    dist[start_point] = 0

    heap = [(0, start_point)]

    while heap:
        cost, start = heappop(heap)

        if cost > dist[start]:
            continue

        for i in road.get(start, []):
            road_cost, next_start = i

            new_cost = cost + road_cost

            if new_cost < dist[next_start]:
                dist[next_start] = new_cost
                heappush(heap, (new_cost, next_start))

    return dist

N, M, X = map(int, input().split())
roads = {}
reverse_roads = {}

for _ in range(M):
    start, end, cost = map(int, input().split())

    roads.setdefault(start, []).append((cost, end))
    reverse_roads.setdefault(end, []).append((cost, start))

go = dijkstra(X, reverse_roads)
back = dijkstra(X, roads)

print(max(go[i] + back[i] for i in range(1, N + 1)))