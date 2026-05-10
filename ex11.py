"""ex11: フィルター in — ERROR を含む行（模範解答）"""

while True:
    try:
        line = input()
    except EOFError:
        break
    if "ERROR" in line:
        print(line)
