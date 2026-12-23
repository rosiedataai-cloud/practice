board = [
    [1, 2, 1, 3, 1],
    [2, 2, 2, 2, 2],
    [1, 0, 1, 0, 1],
    [3, 1, 2, 1, 3]
] 

H, W = len(board), len(board[0])

y, x = map(int, input().split())

# 우 우하 하 좌 
dy = [0, 1, 1, 0]
dx = [1, 1, 0, -1]

ans = 0

for i in range(4):
    ny = y + dy[i]
    nx = x + dx[i]
    if ny < 0 or nx < 0 or ny >= H or nx >= W:
        continue
    ans = max(ans, board[ny][nx])

print(ans)

# 1. 

# for i in range(4):                                  # 4 = len(arr)
#     ny = y + dy[i]
#     nx = x + dx[i]
#     if ny < 0 or nx < 0 or ny >= H or nx >= W:
#         continue
    
#     if ans < board[ny][nx]:
#         ans = board[ny][nx]
#     ans = max(ans, board[ny][ny])

# 2. 태양님 답지

# for i in range(len(HARD_CODE_ARRAY)):
#     _next_y = position_y + direct_y[i]
#     _next_x = position_x + direct_x[i]

#     if _next_y < 0 or _next_x < 0 or _next_y >= HEIGHT or _next_x >= WIDTH:
#         continue

#     result = max(result, HARD_CODE_ARRAY[_next_y][_next_x])

# print(result)