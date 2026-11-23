# 261121. 스위치.
# 1차 시도: 18:11 / 코드구현 37분. 버그 발생. AI 힌트 요청 / 3분 힌트 참조.
# B형 공부가 빛을 본 첫 문제. 졸업

"""
목표: N개의 스위치. 
    1. A부터 B까지 스위치 상태를 반전시키기
    2. C번부터 D번 사이의 스위치 중 켜져 있는 상태의 스위치 개수 세기
핵심로직: Lazy Propagtion
    1. tree와 lazy 만들기. tree에는 자식의 켜진 스위치 개수, lazy에는 스위치 반전 명령 저장
    2. push 함수부터 구현해야 할 듯 하다.
    3. 스위치 반전 함수 작성하자.
    4. 스위치 개수 세는 함수 작성하자
"""

def push(node, start, end):
    if start == end:
        return
    if not lazy[node]:
        return

    mid = (end + start) // 2
    left = node * 2
    right = node * 2 + 1

    tree[left] = (mid - start + 1) - tree[left]
    tree[right] = (end - mid) - tree[right]

    lazy[left] = not lazy[left]
    lazy[right] = not lazy[right]

    lazy[node] = False

    # tree[node] = tree[left] + tree[right]   # 굳이 이 코드가 필요한가?  # 필요없다. 이미 갱신 되어있다. push는 부모트리 계산 불필요

def switch(node, start, end, left, right):
    if start > right or end < left:
        return
    if left <= start and end <= right:
        tree[node] = (end - start + 1) - tree[node]
        lazy[node] = not lazy[node]
        return

    mid = (start + end) // 2
    left_node = node * 2
    right_node = node * 2 + 1

    push(node, start, end)

    switch(left_node, start, mid, left, right)
    switch(right_node, mid + 1, end, left, right)

    tree[node] = tree[left_node] + tree[right_node]

def calculate_switch(node, start, end, left, right):
    if start > right or end < left:
        return 0
    if left <= start and end <= right:
        return tree[node]

    mid = (start + end) // 2
    left_node = node * 2
    right_node = node * 2 + 1

    push(node, start, end)

    left_result = calculate_switch(left_node, start, mid, left, right)
    right_result = calculate_switch(right_node, mid + 1, end, left, right)

    return left_result + right_result


N, M = map(int, input().split())
cmd = [list(map(int, input().split())) for _ in range(M)]

tree = [0] * (4 * N)    # 왜 4를 곱해야하지? 
lazy = [False] * (4 * N)    # lazy는 tree의 개수와 동일하게 맞춰야하는게 맞나?

for x, left, right in cmd:
    if x == 0:
        switch(1, 0, N, left, right)
    else:
        print(calculate_switch(1, 0, N, left, right))