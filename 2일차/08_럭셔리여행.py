# 코코는 S 나라에서의 워킹홀리데이를 끝마치고 고국인 E 나라로 돌아가는 계획을 짜고 있습니다.
# 돌아가는 길에 낭만과 여행을 즐길 겸, 어떤 경유지들을 거치던 신경쓰지 않습니다. 
# 하지만 가는 길에 이미 들렸던 경유지를 또 들리는 낭비는 하고싶지 않습니다. 
# S 나라에서 출발하여 E 나라로 돌아가는 여러 루트 중, 가장 저렴한 루트와, 가장 비싼 루트를 비교해보려고 합니다.
# 항공편의 정보들과 S, E 나라의 정보가 주어졌을 때, S나라에서 E나라로 이동 가능한 최소 비용과 최대 비용을 구하는 프로그램을 작성해 주세요.

# 입력
# 첫 번째 줄에는 전체 나라의 개수 N이 입력됩니다. (0 ≤ N ≤ 10)
# 두 번째 줄부터 N개의 줄에 걸쳐 각 나라간의 항공편의 가격정보가 공백으로 구분되어 주어집니다.(인접 행렬의 형태로 입력됩니다.)
# i번 행의 j번째 숫자가 0이라면, i번 나라에서 j번 나라로 가는 항공편이 없다는 의미입니다.
# i번 행의 j번째 숫자가 양수라면, i번 나라에서 j번 나라로 가는 항공편의 비용을 의미합니다.
# 마지막 줄에는 출발 나라 번호 S와 도착 나라의 번호 E가 입력됩니다. (0 ≤ S, E ≤ N-1, S ≠ E)
# S나라에서 E나라로 도달하지 못하는 경우의 입력은 주어지지 않습니다.

# 출력
# S나라에서 E나라로 가는 여러 루트 중, 최소 비용과 최대 비용을 각 줄에 출력합니다.
# 모든 항공편의 가격정보의 합은 32bit(integer) 정수범위 이내임이 보장됩니다.

# 입력 예시 1
# 4
# 0 15 10 27
# 2 0 0 1
# 0 5 0 8
# 0 0 0 0
# 0 3

# 인접행렬로 받아서 adj[i][j] 비용 계산 -> S 출발해서 -> 현재 위치, 사용 비용 저장 ->

from collections import deque
N = int(input())
# N x N 인접행렬 입력
adj = [list(map(int, input().split())) for _ in range(N)]
# 시작위치, 도착위치 입력
S, E = map(int, input().split())

q = deque()
q.append((S, 0, {S}))                           # 방문했던 위치들도 담아보자 -> {S}

max_v = 0                                       # max는 -float('inf') 이거 자주씀
min_v = float('inf')                            # 무한대

while q:
    cur, cost, visited = q.popleft()

    if cur == E:
        max_v = max(max_v, cost)                 # 이 조건을 어떻게 짜줄지 가 문제 해결의 관건
        min_v = min(min_v, cost)
        continue

    for nxt in range(N):                         # 간선체크
        if nxt in visited:
            continue
        if adj[cur][nxt] == 0:
            continue
        q.append((nxt, cost + adj[cur][nxt], visited | {nxt}))

print(min_v)
print(max_v)

# visited # 여러번 도착 아니고 한번만 도착