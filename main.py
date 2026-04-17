# 1-mashq
nums = [-2,1,-3,4,-1,2,1,-5,4]

cur = max_sum = nums[0]

for n in nums[1:]:
    cur = max(n, cur+n)
    max_sum = max(max_sum, cur)

print(max_sum)
# 2-mashq
matrix = [[1,2,3],[4,5,6],[7,8,9]]

res = []
while matrix:
    res += matrix.pop(0)
    matrix = list(zip(*matrix))[::-1]

print(res)
# 3-mashq
nums = [3,0,1]
n = len(nums)

print(n*(n+1)//2 - sum(nums))
# 4-mashq
words = ["a","bb","ccc"]

d = {}
for w in words:
    d.setdefault(len(w), []).append(w)

print(d)
# 5-mashq
s = "aabbccdde"

odd = set()
for c in s:
    if c in odd:
        odd.remove(c)
    else:
        odd.add(c)

print(len(odd) <= 1)
