"""ex20: 変換 replace — カンマ削除（模範解答）"""

while True:
    try:
        line = input()
    except EOFError:
        break
    text = line.replace(",", "")
    print(text)
