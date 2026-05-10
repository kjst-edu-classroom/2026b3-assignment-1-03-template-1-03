"""ex21: 累積 + replace — 金額の合計（模範解答）"""

total = 0
while True:
    try:
        line = input()
    except EOFError:
        break
    text = line.replace(",", "")
    number = int(text)
    total = total + number
print(total)
