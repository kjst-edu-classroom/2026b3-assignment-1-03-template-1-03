"""ex28: split — 404 の件数を数える（スクラッチ模範解答）"""

count = 0
while True:
    try:
        line = input()
    except EOFError:
        break
    parts = line.split()
    status = int(parts[3])
    if status == 404:
        count = count + 1
print(count)
