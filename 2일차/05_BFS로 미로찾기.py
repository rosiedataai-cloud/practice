# 4 x 4 지도가 아래와 같이 주어집니다.
# 1이 써있는 곳은 벽이기에, 지나갈 수 없습니다.
# 시작과 종료 좌표를 입력받고, 시작 좌표에서 종료 좌표까지 최소 몇 회의 이동으로 갈 수 있는지 알아내고자 합니다.
# BFS 알고리즘을 사용하여 길을 찾아주세요.
 
# [예시] 시작 좌표 (0, 0) 과 도착 좌표 (3, 3) 이 입력 될때, 결과는 6회입니다.

# 입력
# 시작 좌표 Y1 X1 를 입력 받습니다.
# 그 다음 줄에 종료 좌표 Y2 X2 를 입력 받습니다.

# 출력
# 시작 좌표 부터 종료 좌표까지 최소 몇번 만에 도착할 수 있는지 출력해주세요.

# 입력 예시 1
# 0 0
# 3 3

# start , end y,x

import sys
sys.stdin = open("input.txt")
input = sys.stdin.readline

sy, sx = map(int, input().split())
ey, ex = map(int, input().split())

# print(sy, sx, ey, ex)

# 미로 만들기
# 4방향으로 가는 것이 간선, 갈수 있는지 분기처리 해줘야. 양방향은 방문체크 해줘야. 

N = 4 
board = [
    [0, 0, 0, 0],
    [1, 1, 0, 1],
    [0, 0, 0, 0],
    [1, 0, 1, 0],
]

visited = [[False] * N for i in range(N)]
#           [-1] -> -1이 아니면 방문한거임

# 이동 방향 배열, 상 우 하 좌
dy = [-1, 0, 1, 0]
dx = [0, 1, 0, -1]

# 처음 들어가는거, q가 따로 있긴하지만 
from collections import deque

q = deque() # q를 만들어주기, 시작지점 담기(start y,x -> sy sx)
q.append((sy, sx, 0))          # 0 -> 이동거리

visited[sy][sx] = True

while q: 
    cy, cx, dist = q.popleft()

    if cy == ey and cx == ex: 
        print(f'{dist}회')              # 거리만큼 이동했다는걸을 회로 찍고 break
        break

    # 미로찾기에서 상하좌우
    for i in range(4):
        ny = cy + dy[i]
        nx = cx + dx[i]
        # 1) 범위 체크 
        if ny < 0 or nx < 0 or ny >= N or nx >= N:
            continue
        # 2) 벽 체크
        if board[ny][nx] == 1:
            continue
        # 3) 방문 체크 
        if visited[ny][nx]:
            continue
        visited[ny][nx] = True
        q.append((ny, nx, dist + 1))

