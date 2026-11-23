# 261123. XOR. P3
# 1차 시도: 16:51
# XOR이라니. 처음 배우는군.  ^ 이 괜히 있는게 아니었어. **이나 쓰고 말이야.
"""
목표: N 크기의 수열이 주어진다.
    1. 주어진 길이에 k를 xor한다
    2. 주어진 범위를 모두 xor하여 출력한다
    3. 위 두 종류의 쿼리를 수행하라
핵심로직: 
    1. 어차피 이건 시간복잡도 싸움이다.
    2. Lazy Propagation을 쓰자.
    3. Xor 하는 k값을 lazy에 담아두면 된다.
    4. 그러면 일단 push 함수를 만들자
"""

def push(node, start, end):
    if start == end:
        return

    mid = (start + end) // 2
    left = node * 2
    right = node * 2 + 1

    tree[left] ^= lazy[node]
    tree[right] ^= lazy[node]

    lazy[right] = lazy[node]
    lazy[left] = lazy[node]

    lazy[node] = None

def brain(node, start, end, left, right, value):
    if start > right or end < left:
        return

    if left <= start and end <= right:
        tree[node] ^= value
        lazy[node] = value
        return

    mid = (start + end) // 2
    left_node = node * 2
    right_node = node * 2 + 1

    push(node, start, end)

    brain(left_node, start, mid, left, right, value)
    brain(right_node, mid + 1, end, left, right, value)

    tree[node] = tree[left_node] + tree[right_node]

def accel(node, start, end, left, right, result):
    if start < 

    



XOR = 1 ^ 3


N = int(input())
arr = list(map(int, input().split()))
M = int(input())
cmd = [list(map(int, input().split())) for _ in range(M)]

tree = [0] * (4 * N)   # 왜 tree의 크기가 4 * N 이지? 아직 이해를 못했다. 설명할 수 없다.
lazy = [None] * (4 * N)

for c in cmd:   # 브레인 악셀이다
    if c[0] == 1:
        left, right, value = cmd[1:]
        brain(1, 0, N, left, right, value)
    else:
        left, right = cmd[1:]
        print(accel(1, 0, N, left, right, 0))