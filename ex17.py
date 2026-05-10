"""ex17: 状態 — 連続空行をまとめる（模範解答、ex16 と等価）"""

previous_blank = False

while True:
    try:
        line = input()
    except EOFError:
        break

    if line.strip() == "":
        if previous_blank == False:
            print("")
        previous_blank = True
    else:
        print(line)
        previous_blank = False
