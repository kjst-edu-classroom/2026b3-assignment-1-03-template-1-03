"""ex18: 状態 — 同じ行が連続したら2回目以降を出さない（スクラッチ模範解答）"""

previous_line = None

while True:
    try:
        line = input()
    except EOFError:
        break
    if line != previous_line:
        print(line)
    previous_line = line
