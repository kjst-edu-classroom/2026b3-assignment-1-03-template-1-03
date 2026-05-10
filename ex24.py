"""ex24: 累積 — 平均（模範解答）"""

total = 0
count = 0
while True:
    try:
        line = input()
    except EOFError:
        break
    number = int(line)
    total = total + number
    count = count + 1

if count > 0:
    print(total / count)
else:
    print("データがありません")
