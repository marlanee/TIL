def kth(node, start, end, k):
    if start == end:
        return start
    mid = (start + end) // 2
    if k <= tree[node * 2]:
        return kth(node * 2, start, mid, k)
    else:
        k -= tree[node * 2]
        return kth(node * 2 + 1, mid + 1, end, k)

arr = [1, 3, 2, 4, 0, 3, 5, 3]

# tree가 이미 구축되어 있다고 가정
print(kth(1, 0, 7, 13))

# 출력: 5
# 이분 탐색 느낌인가?

def update(node, start, end, idx, diff):
    if start == end:
        if kth(node, start, end) == idx:
            tree[node] += diff
        return
    
    

def pop_kth(k):
    