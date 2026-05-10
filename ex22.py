"""ex22: 累積和 (cumsum) を毎回出す（スクラッチ模範解答）"""

total = 0
while True:
    try:
        line = input()
    except EOFError:
        break
    total = total + int(line)
    print(total)
