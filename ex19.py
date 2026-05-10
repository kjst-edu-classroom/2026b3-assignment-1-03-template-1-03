"""ex19: 累積 — 数値の合計（模範解答）"""

total = 0
while True:
    try:
        line = input()
    except EOFError:
        break
    number = int(line)
    total = total + number
print(total)
