# 261123. XOR. P3
# 1차 시도: 16:51
# XOR이라니. 처음 배우는군.  ^ 이 괜히 있는게 아니었어. **이나 쓰고 말이야.
# 261130. 복습 필요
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

def build(node, start, end):
    if start == end:
        tree[node] = arr[end]
        return

    mid = (start + end) // 2
    left = node * 2
    right = node * 2 + 1

    build(left, start, mid)
    build(right, mid + 1, end)

    tree[node] = tree[left] ^ tree[right]


def push(node, start, end):
    if start == end:
        return
    if lazy[node] == 0:
        return

    mid = (start + end) // 2
    left = node * 2
    right = node * 2 + 1

    if (mid - start + 1) % 2:
        tree[left] ^= lazy[node]
    if (end - mid) % 2:
        tree[right] ^= lazy[node]

    lazy[left] ^= lazy[node]
    lazy[right] ^= lazy[node]

    lazy[node] = 0

def brain(node, start, end, left, right, value):
    if value == 0:
        return
    if start > right or end < left:
        return
    if left <= start and end <= right:
        if (end - start + 1) % 2:
            tree[node] ^= value
        lazy[node] ^= value
        return

    mid = (start + end) // 2
    left_node = node * 2
    right_node = node * 2 + 1

    push(node, start, end)

    if left <= mid:
        brain(left_node, start, mid, left, right, value)
    if right > mid:
        brain(right_node, mid + 1, end, left, right, value)

    tree[node] = tree[left_node] ^ tree[right_node]

def accel(node, start, end, left, right):
    if start > right or end < left:
        return 0
    if left <= start and end <= right:
        return tree[node]

    mid = (start + end) // 2
    left_node = node * 2
    right_node = node * 2 + 1

    push(node, start, end)

    left_result = 0
    right_result= 0

    if left <= mid:
        left_result = accel(left_node, start, mid, left, right)
    if right > mid:
        right_result = accel(right_node, mid + 1, end, left, right)

    return left_result ^ right_result
    
import sys
input = sys.stdin.buffer.readline

N = int(input())
arr = list(map(int, input().split()))
M = int(input())

tree = [0] * (4 * N)
lazy = [0] * (4 * N)   # 4는 인덱스 에러를 방지하기 위한 일련의 조건이다.

build(1, 0, N - 1)

answers= []

for _ in range(M):
    c = list(map(int, input().split()))
    if c[0] == 1:
        brain(1, 0, N - 1, c[1], c[2], c[3])
    else:
        answers.append(str(accel(1, 0, N - 1, c[1], c[2])))

sys.stdout.write('\n'.join(answers))