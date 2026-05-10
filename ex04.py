"""ex04: try-except EOFError — エコー（模範解答）"""

while True:
    try:
        line = input()
    except EOFError:
        break
    print(line)
