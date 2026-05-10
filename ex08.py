"""ex08: フィルター strip — 空行削除（模範解答）"""

while True:
    try:
        line = input()
    except EOFError:
        break
    if line.strip() != "":
        print(line)
