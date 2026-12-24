# 다음 트리를 보고 인접리스트를 하드코딩합니다.
# 최고 조상 노드 부터 탐색하여 BFS 탐색 순서를 출력해 보세요.

# 출력
# BFS 탐색 순서
# 이 알고리즘의 특징은 몇번 반복될지 모름, 언제 끝날지는 앎 -> for문쓰기 어려움 -> while을 씀 -> q가 빌때 까지

adj = {
    0 : [],
    1 : [4],
    2 : [],
    3 : [2],
    4 : [0, 6],
    5 : [3, 1],
    6 : []    
}
# 없는 것도 좀 채워줌

from collections import deque
# q 만들기, 추가 : append, 삭제 : popleft
q = deque()

q.append(5)
ans = []

while q:
    cur = q.popleft() # cur(현재) q에 맨 앞에 있는걸 뺀다
    ans.append(cur)

    # if cur in adj.key(): -> 비어있으면 key가 없어서 에러났을텐데 미리 없는걸 채워놨기 때문에 이걸 안써두 돼
    #     continue
    for nxt in adj[cur]:
        q.append(nxt)

print(*ans)