"""ex23: 累積 — 件数を数える（模範解答）"""

count = 0
while True:
    try:
        line = input()
    except EOFError:
        break
    count = count + 1
print(count)
