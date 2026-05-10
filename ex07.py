"""ex07: try-except EOFError — 行末に "!" をつける（スクラッチ模範解答）"""

while True:
    try:
        line = input()
    except EOFError:
        break
    print(line + "!")
