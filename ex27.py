"""ex27: split — アクセスログから 400 以上を抽出（模範解答）"""

while True:
    try:
        line = input()
    except EOFError:
        break
    parts = line.split()
    status = int(parts[3])
    if status >= 400:
        print(line)
