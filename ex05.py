"""ex05: try-except EOFError — 大文字化（模範解答）"""

while True:
    try:
        line = input()
    except EOFError:
        break
    print(line.upper())
