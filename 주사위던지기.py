# 주사위를 던진 횟수 N과 출력형식 M을 입력 받아서 M의 값에 따라 각각 아래와 같이 출력하는 프로그램을 작성하시오.
# M = 1 : 주사위를 N번 던져서 나올 수 있는 모든 경우
# M = 2 : 주사위를 N번 던져서 중복이 되는 경우를 제외하고 나올 수 있는 모든 경우
# M = 3 : 주사위를 N번 던져서 모두 다른 수가 나올 수 있는 모든 경우

# * 중복의 예
# 1 1 2 와 중복 : 1 2 1, 2 1 1
# 1 2 3 과 중복 : 1 3 2, 2 1 3, 2 3 1, 3 1 2​, 3 2 1

# 입력
# 첫 줄에 주사위를 던진 횟수 N(2≤N≤5)과 출력모양 M(1≤M≤3)이 들어온다.

# 출력
# 주사위를 던진 횟수 N에 대한 출력모양을 출력한다.

# 입력 예시 1
# 3 1

N, M = map(int, input().split())

# M == 1
ans = []
def M1(cnt):
    if cnt == N:
        print(*ans)
        return
    for i in range(1, 7):
        ans.append(i)
        M1(cnt + 1)
        ans.pop()

# M == 2
def M2(cnt):
    if cnt == N:
        print(*ans)
        return
    # 바로 전에 나온 수와 같아야함 ans[-1]
    # 삼항 연산
    
    # start = 1 if len(ans) == 0 else ans[-1]
    if len(ans) == 0:
        start =1
    else:
        start = ans [-1]

    for i in range(start, 7): # 두번째의 키포인트 start로 바꿔주기
        ans.append(i)
        M2(cnt + 1)
        ans.pop()

M2(0)

# M == 3
def M3(cnt):
    if cnt == N:
        print(*ans)
        return            

    for i in range(1, 7):
        if i not in ans:
            ans.append(i)
       #if i in ans:            # M3에는 조건문이 키포인트
       #    continue
       #    ans.append(i)   
            M3(cnt + 1)
            ans.pop()

dice(0)
# -------------------------------------------------------------------------------
# 정답

N, M = map(int, input().split())
ans = []

def M1(cnt):
    if cnt == N:
        print(*ans)
        return
    for i in range(1, 7):
        ans.append(i)
        M1(cnt + 1)
        ans.pop()

def M2(cnt):
    if cnt == N:
        print(*ans)
        return
    if len(ans) == 0:
        start = 1
    else:
        start = ans[-1]
    for i in range(start, 7):
        ans.append(i)
        M2(cnt + 1)
        ans.pop()

def M3(cnt):
    if cnt == N:
        print(*ans)
        return
    for i in range(1, 7):
        if i not in ans:
            ans.append(i)
            M3(cnt + 1)
            ans.pop()

if M == 1:
    M1(0)
elif M == 2:
    M2(0)
else:
    M3(0)
