"""ex15: 状態 — 0埋め2桁の行番号（模範解答）"""

number = 1
while True:
    try:
        line = input()
    except EOFError:
        break
    print(f"{number:02d}: {line}")
    number = number + 1
