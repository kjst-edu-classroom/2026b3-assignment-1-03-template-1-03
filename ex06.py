"""ex06: try-except EOFError — 行頭に "> " をつける（模範解答）"""

while True:
    try:
        line = input()
    except EOFError:
        break
    print("> " + line)
