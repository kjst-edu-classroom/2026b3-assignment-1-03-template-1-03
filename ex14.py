"""ex14: 状態 — 行番号（模範解答）"""

number = 1
while True:
    try:
        line = input()
    except EOFError:
        break
    print(f"{number}: {line}")
    number = number + 1
