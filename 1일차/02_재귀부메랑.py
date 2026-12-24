# index 숫자 한개를 입력받으세요
# 해당 index부터 0번 index까지 출력 한 후
# 0번 index부터 입력받은 index까지 출력 하는 프로그램을 작성 해 주세요.
# 재귀호출을 이용하여 문제를 풀어주세요.

# ex ) 3
# 1 4 7 3 7 4 1

# 입력
# 0
# 출력
# 0

# 입력 예시 1
# 3
# 출력 예시 1
# 1 4 7 3 7 4 1

# 배열
arr = [3, 7, 4, 1, 9, 4, 6, 2]
idx = int(input())

ans = []

def rec(idx):
    ans.append(arr[idx])
    if idx > 0:
        rec(idx - 1)
        # 
        ans.append(arr[idx])

rec(idx)
print(*ans)
