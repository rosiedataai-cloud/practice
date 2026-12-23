# 마이클잭슨은앞으로 갔다가 뒤로가는 백스탭 춤을 추곤합니다.
# 이 무브먼트(움직임)를 재귀를 사용해 출력해주세요.
# 만약, 3 5 4 6 2 9를 입력 받으면 3 5 4 6 2 9 2 6 4 5 3이 출력 됩니다.

# 입력
# 0
# 출력
# 0

# 입력 예시 1
# 1 2 3 4 5 6
# 출력 예시 
# 1 2 3 4 5 6 5 4 3 2 1

moves = input().split()
N = len(moves)

ans = []

# 재귀함수 만들기
def rec(idx):
    ans.append(moves[idx])
    if idx + 1 < N:
        rec(idx + 1)
        ans.append(moves[idx]) # 안밖의 print 결과물이 달라서 주의 , (밖print) 호출이 먼저 되고 출력이라서 123456654321 _ 6이 2번 출력
    # if idx + 1 == N #     idx + 1 이 N이면 

rec(0)   # print 0-1-2-3
print(*ans)

moves = input().split()
N = len(moves)
ans = []

def rec(idx):
    ans.append(moves[idx])