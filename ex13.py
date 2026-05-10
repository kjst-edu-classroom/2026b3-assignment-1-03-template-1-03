"""ex13: 複数キーワード — or で組み合わせる（スクラッチ模範解答）"""

while True:
    try:
        line = input()
    except EOFError:
        break
    if "ERROR" in line or "INFO" in line:
        print(line)
