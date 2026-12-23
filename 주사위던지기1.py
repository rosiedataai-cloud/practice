# 주사위를 던진 횟수 N를 입력받아 나올 수 있는 모든 조합을 출력해주세요.

# 입력
# 첫 줄에 주사위를 던진 횟수 N(2≤N≤5)가 주어집니다.

# 출력
# 주사위를 던진 횟수 N에 대한 출력모양을 출력합니다.

# 앞의 숫자가 작은 조합부터 출력합니다.

# 입력 예시 1
# 1

# 몇 번 던질것이냐
N = int(input()) 

ans = []

def dice(cnt): 
    # 카운트가 N번 될때 그만
    if cnt == N:            
        print(*ans, sep="")
        return
        
    for i in range(1, 7): 
        ans.append(i)
        dice(cnt + 1)
        # 맨 마지막 요소가 빠진다 =pop
        ans.pop() 

# 0부터 시작해야 3개가 담긴다
dice(0)

#--
