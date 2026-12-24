alphabet = [
	['A', 'B', 'C'],
    ['A', 'G', 'H'],
    ['H', 'I', 'J'],
    ['K', 'A', 'B'],
    ['A', 'B', 'C']
]

arr = []

for row in alphabet:                # 한줄씩
    for alpha in row:
        arr.append(alpha)

# arr.sort()

# 4. 여러개를 동시에 정렬하고 싶을 때
# arr.sort(key) 

# 5.
arr.sort(key=lambda alpha: [len(alpha), alpha])

# 6.
# for row in alphabet:
# print


# 1.
#print(arr)

# 2.
# for a in arr:
#     print(a, end="")

# 3.
# print(*arr, sep="")