"""ex10: replace で ? を削除（スクラッチ模範解答）"""

while True:
    try:
        line = input()
    except EOFError:
        break
    print(line.replace("?", ""))
