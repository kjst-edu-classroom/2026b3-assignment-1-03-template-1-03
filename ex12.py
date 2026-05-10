"""ex12: フィルター not in — DEBUG を含まない行（模範解答）"""

keyword = "DEBUG"
while True:
    try:
        line = input()
    except EOFError:
        break
    if keyword not in line:
        print(line)
