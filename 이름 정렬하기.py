N = int(input())

# 1.
names = []

for i in range(N):
    name = input()
    names.append(name)

# 2. 
# names = [input() for _ in range(N)]

names.sort(key=lambda 이름: [len(이름), 이름])
#                      1) 이름의 길이함수, 2) 사전순

for name in names:
    print(name)