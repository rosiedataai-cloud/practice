arr = [
        [3, 5, 4],
        [1, 1, 2],
        [1, 3, 9],
]

# y, x = 1, 1
y, x = map(int, input().split())

# 상 하 좌 우
dy = [-1, 1, 0, 0]
dx = [0, 0, -1, 1]

# 합을 저장해놓을 변수
ans = 0

for i in range(4):           # 4번 반복
    ny = y + dy[i]
    nx = x + dx[i]

    if ny < 0 or nx < 0:
        continue
    if ny >= len(arr) or nx >= len(arr[0]):    # len(arr) =3
        continue

    ans += arr[ny][nx]

print(ans)

# 좌표 벗어나는 문제는 if 사용


# map(함수, 배열)
map(int, input().split())





# 1.
# input().split()  # "1 1" -> ["1", "1"]

