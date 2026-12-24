# N x N 크기의 인접 행렬이 주어졌을 때, 너비 우선 탐색 (BFS)를 0번 노드부터 진행하여, 접근한 노드 순서대로 출력하는 프로그램을 작성하시오.
# 접근한 한 노드에서 접근할 수 있는 노드가 2개 이상이라면, 더 작은 번호의 노드 순으로 접근합니다.

# [예시 1]
# 다음은 샘플 1번을 시각화한 것입니다. 0 -> 1 -> 2 -> 3 순으로 접근하게 됩니다.

# [예시 2]
# 다음은 샘플 입력 2를 시각화한 것입니다. 0 -> 1 -> 3 -> 4 -> 2 순으로 접근하게 됩니다.

# 입력
# 첫번째 줄에 인접행렬의 크기 N을 입력합니다. (1 <= N <= 10)
# 두번째줄부터 N개의 줄에 걸쳐 N개의 자연수가 공백으로 구분되어 입력됩니다.
# i번째 줄의 j번째 입력은 i번 노드와 j번 노드의 연결 정보를 나타냅니다.
# 0은 연결이 되어있지 않다는 것을 의미하며, 1은 양방향 연결이 되어있다는 것을 의미합니다.

# 출력
# 첫번째 줄에 0번부터 BFS를 진행하여 접근한 노드들을 순서대로 공백으로 구분하여 출력합니다.
from collections import deque

N = int(input())

# 인접행렬 입력
adj = []
for _ in range(N):
    adj.append(list(map(int, input().split())))

q = deque([0])            # 0번 노드부터 시작

visited = [False] * N
visited[0] = True
ans = []

while q:
    cur = q.popleft()
    ans.append(cur)

    for i in range(N):            # 0번부터 → 작은 번호 순으로 접근
        # 연결 체크
        if adj[cur][i] == 0:
            continue
        # 방문 체크
        if visited[i]:
            continue
        visited[i] = True
        q.append(i)

print(*ans)