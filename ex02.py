"""ex02: while True と break — 大文字化（模範解答）"""

while True:
    line = input()
    if line == "q":
        break
    print(line.upper())
