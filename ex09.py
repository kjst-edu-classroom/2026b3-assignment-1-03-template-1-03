"""ex09: フィルター strip — 前後の空白も除く（模範解答）"""

while True:
    try:
        line = input()
    except EOFError:
        break
    text = line.strip()
    if text != "":
        print(text)
