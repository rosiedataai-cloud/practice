# DFS는 그래프 / 트리를 탐색하는 방법입니다. 
# 배열과 링크드리스트 자료구조는 for문으로 쉽게 탐색이 가능하지만, 그래프 같은 자료구조는 for문으로 탐색이 어렵습니다.
# 그렇기에 그래프 / 트리를 탐색할때에는  DFS 또는 BFS를 활용합니다. 
# N x N 그래프를 인접 행렬로 입력 받고, DFS 탐색 순서대로 출력 해 주세요.

# [예시]
# 만약 아래와 같은 인접행렬을 입력받았다면,0 2 5 6 3 1 4 를 출력합니다.

# 입력
# 첫 번째 줄에 노드의 수 n을 입력받습니다.
# 다음 n개의 줄에 걸쳐 인접행렬에 대한 정보가 주어집니다.
# 각 인접 행렬의 줄 번호i, 칸 번호j, 해당 위치의 값 Aij라고 할 때
# Aij가 1이면 i번 node에서j번 node로 갈 수 있다는 것을 의미합니다.

# 출력
# 0번 노드를 시작으로 DFS로 탐색하였을 때, 방문하는 노드들을 순서대로 출력합니다.

# 입력 예시 1
# 7
# 0 0 1 1 1 0 0 
# 0 0 0 0 0 0 0
# 0 0 0 0 0 1 1
# 0 1 0 0 0 0 0
# 0 0 0 0 0 0 0
# 0 0 0 0 0 0 0
# 0 0 0 0 0 0 0

# N = int(input())

# # N x N 인접행력 입력받기
# adj = []
# for i in range(N):
#     row = list(map(int, input().split()))
#     adj.append(row)

# ans = []

# def dfs(node):
#     ans.append(node)     # 들어온 순서대로 출력한다
    
#     for nxt in range(N):
#         if adj[node][nxt] == 1:
#             dfs(nxt)
#         # adj[node][nxt]
    
# dfs(0)

######################################################
# 순환하는 노드가 있다고 가정하고 체크 -> 방문처리 -> 재귀 -> 종료조건이 중요 1, 종료조건2 중요
N = int(input())

adj = []
for i in range(N):
    row = list(map(int, input().split()))
    adj.append(row)

ans = []
visited = [False] * N

def dfs(node):
    if visited[node]:
        return
    visited[node] = True
    ans.append(node)    
    
    for nxt in range(N):
        if adj[node][nxt] == 1:
            dfs(nxt)
       
dfs(0)
print(*ans)
######################################################
# 방법 2

ans = []
stack = [0]
visited = [False] * N
visited[0] = True
while stack:
    cur = stack.pop()
    ans.append(cur)                                  # ← 꺼낸 순서대로 기록
    for nxt in range(N-1, -1, -1):                 # ← 큰 번호부터 넣기
        if adj[cur][nxt] == 1 and not visited[nxt]:
            visited[nxt] = True
            stack.append(nxt)
print(*ans)