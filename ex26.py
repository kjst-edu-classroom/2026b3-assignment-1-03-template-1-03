"""ex26: split — 名前を取り出す（模範解答）"""

while True:
    try:
        line = input()
    except EOFError:
        break
    parts = line.split()
    print(parts[0])
