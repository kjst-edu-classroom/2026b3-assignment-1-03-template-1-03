"""非公開テスト（採点用、solution ブランチでのみ管理）

公開テストの追加検証。境界値や別入力での挙動を確認する。
"""

import subprocess


def run_script(filename, stdin=""):
    return subprocess.run(
        ["uv", "run", filename],
        input=stdin,
        capture_output=True,
        text=True,
        timeout=10,
    )


class TestScriptsHidden:
    """全スクリプトの追加検証（境界値・別入力）"""

    # --- ex01: q が単独行のみ終了文字 ---
    def test_ex01_q_inside_word_not_terminator(self):
        result = run_script("ex01.py", stdin="quick\napple\nq\n")
        out = result.stdout
        assert "quick" in out, \
            "ex01.py: 'quick' は q で始まるが終了文字ではないので出力されるべき"
        assert "apple" in out

    def test_ex01_immediate_q(self):
        result = run_script("ex01.py", stdin="q\n")
        assert result.returncode == 0
        assert result.stdout.strip() == "", \
            "ex01.py: 最初に q が来たら何も出力せずに終了"

    # --- ex02: 大文字化が保持されている ---
    def test_ex02_already_upper(self):
        result = run_script("ex02.py", stdin="HELLO\nq\n")
        assert "HELLO" in result.stdout

    # --- ex03: end が来たら以降は読まない ---
    def test_ex03_end_terminates(self):
        result = run_script("ex03.py", stdin="x\ny\nend\nz\n")
        out = result.stdout
        assert "x" in out and "y" in out
        assert "z" not in out, "ex03.py: end 以降の z は出力してはいけない"

    # --- ex04: 1行のみでも動く ---
    def test_ex04_single_line(self):
        result = run_script("ex04.py", stdin="hello\n")
        assert result.returncode == 0
        assert "hello" in result.stdout

    # --- ex05: 既に大文字 / 数字 ---
    def test_ex05_with_digits(self):
        result = run_script("ex05.py", stdin="abc123\n")
        assert "ABC123" in result.stdout, \
            "ex05.py: 数字混じりでも英字部分は大文字化される"

    # --- ex06: 行の中身がそのまま追加されている ---
    def test_ex06_preserves_line(self):
        result = run_script("ex06.py", stdin="hello world\n")
        assert "> hello world" in result.stdout

    # --- ex07: 空入力でクラッシュしない ---
    def test_ex07_empty_input(self):
        result = run_script("ex07.py", stdin="")
        assert result.returncode == 0, \
            "ex07.py: 空入力でクラッシュ（EOFError を受けていない可能性）"

    # --- ex08: 全部空行のとき ---
    def test_ex08_all_empty(self):
        result = run_script("ex08.py", stdin="\n\n\n")
        assert result.returncode == 0
        assert result.stdout.strip() == "", \
            "ex08.py: 全部空行のときは何も出力されないはず"

    # --- ex09: 前後の空白が出力からも除かれる ---
    def test_ex09_strips_in_output(self):
        result = run_script("ex09.py", stdin="   apple   \n")
        out = result.stdout.strip("\n")
        # 出力された行に前後の空白がない
        assert out == "apple", \
            f"ex09.py: 出力からも前後の空白が除かれているべき: {out!r}"

    # --- ex10: replace で ? を削除 ---
    def test_ex10_multiple_question_marks(self):
        result = run_script("ex10.py", stdin="A??B?\nC?\n")
        out = result.stdout
        assert "AB" in out, "ex10.py: 連続する ? もすべて削除されるべき"
        assert "C" in out
        assert "?" not in out, "ex10.py: ? が残っています"

    def test_ex10_no_question_marks(self):
        """? を含まない行はそのまま出力される"""
        result = run_script("ex10.py", stdin="hello\nworld\n")
        out = result.stdout
        assert "hello" in out
        assert "world" in out

    # --- ex11: ERROR が複数あるとき ---
    def test_ex11_multiple_matches(self):
        result = run_script(
            "ex11.py",
            stdin="INFO ok\nERROR fail\nDEBUG x\nERROR another\n",
        )
        assert result.stdout.count("ERROR") == 2

    # --- ex12: ERROR は残る ---
    def test_ex12_keeps_error(self):
        result = run_script(
            "ex12.py",
            stdin="INFO ok\nDEBUG x\nERROR fail\nDEBUG y\n",
        )
        out = result.stdout
        assert "DEBUG" not in out
        assert "ERROR fail" in out
        assert "INFO ok" in out

    # --- ex13: ERROR と INFO の両方が残り、DEBUG だけ消える ---
    def test_ex13_or_filter(self):
        result = run_script(
            "ex13.py",
            stdin="INFO 1\nDEBUG 2\nERROR 3\nINFO 4\nDEBUG 5\n",
        )
        out = result.stdout
        assert "INFO 1" in out
        assert "INFO 4" in out
        assert "ERROR 3" in out, \
            "ex13.py: ERROR を含む行も or で残す必要があります"
        assert "DEBUG" not in out, "ex13.py: DEBUG 行は出力されてはいけません"

    def test_ex13_only_debug_input(self):
        """DEBUG しかない入力では何も出力されない"""
        result = run_script("ex13.py", stdin="DEBUG x\nDEBUG y\n")
        assert result.returncode == 0
        assert result.stdout.strip() == "", \
            "ex13.py: ERROR/INFO がない入力では空出力"

    # --- ex14: 1行入力でも 1: が出る ---
    def test_ex14_single_line(self):
        result = run_script("ex14.py", stdin="hello\n")
        assert "1: hello" in result.stdout

    # --- ex15: 0埋め2桁の境界（10行以上） ---
    def test_ex15_two_digit_format(self):
        stdin = "".join(f"item{i}\n" for i in range(1, 4))
        result = run_script("ex15.py", stdin=stdin)
        out = result.stdout
        assert "01: item1" in out
        assert "02: item2" in out
        assert "03: item3" in out

    # --- ex16: 単独空行は残る ---
    def test_ex16_single_blank_preserved(self):
        result = run_script("ex16.py", stdin="a\n\nb\n")
        # a と b の間に1行だけ空行が残るパターン
        assert "a" in result.stdout
        assert "b" in result.stdout
        assert "\n\n" in result.stdout, \
            "ex16.py: 単独の空行は残すべき"

    def test_ex16_no_blanks_input(self):
        result = run_script("ex16.py", stdin="a\nb\nc\n")
        out = result.stdout
        assert "a" in out and "b" in out and "c" in out

    # --- ex17: ex16 と同じ仕様 ---
    def test_ex17_compresses(self):
        result = run_script("ex17.py", stdin="a\n\n\nb\n")
        assert "\n\n\n" not in result.stdout

    # --- ex18: 重複ではない並びはそのまま ---
    def test_ex18_no_dupes(self):
        result = run_script("ex18.py", stdin="a\nb\nc\n")
        out = result.stdout.strip().split("\n")
        assert out == ["a", "b", "c"]

    def test_ex18_separated_dupes(self):
        """連続でなければ重複してもそのまま出力される"""
        result = run_script("ex18.py", stdin="a\nb\na\n")
        out = result.stdout.strip().split("\n")
        assert out == ["a", "b", "a"], \
            f"ex18.py: 連続していない重複は残すべき。実際: {out}"

    # --- ex19: 0 やマイナス ---
    def test_ex19_with_zero_and_negative(self):
        result = run_script("ex19.py", stdin="10\n-5\n0\n3\n")
        # 10 - 5 + 0 + 3 = 8
        assert "8" in result.stdout

    # --- ex20: 複数カンマ ---
    def test_ex20_multiple_commas(self):
        result = run_script("ex20.py", stdin="1,000,000\n")
        assert "1000000" in result.stdout

    # --- ex21: 全角数字対応 ---
    def test_ex21_fullwidth(self):
        result = run_script("ex21.py", stdin="１００\n２００\n")
        assert "300" in result.stdout, \
            "ex21.py: 全角数字 100+200=300 が出力されません"

    def test_ex21_no_commas(self):
        result = run_script("ex21.py", stdin="100\n200\n")
        assert "300" in result.stdout

    # --- ex22: cumsum、毎回出る ---
    def test_ex22_cumsum_other_input(self):
        result = run_script("ex22.py", stdin="1\n2\n3\n4\n")
        # cumsum: 1, 3, 6, 10
        lines = result.stdout.strip().split("\n")
        assert lines == ["1", "3", "6", "10"], \
            f"ex22.py: 累積和 (1, 3, 6, 10) が出力されない:\n{result.stdout!r}"

    def test_ex22_cumsum_single(self):
        result = run_script("ex22.py", stdin="42\n")
        assert "42" in result.stdout

    # --- ex23: 空入力で 0 ---
    def test_ex23_empty_zero(self):
        result = run_script("ex23.py", stdin="")
        assert result.returncode == 0
        assert "0" in result.stdout, "ex23.py: 空入力なら件数 0 が出力される"

    # --- ex24: 別の入力で平均 ---
    def test_ex24_other_average(self):
        result = run_script("ex24.py", stdin="10\n20\n30\n")
        # 60 / 3 = 20.0
        assert "20" in result.stdout

    # --- ex25: 標準偏差 ---
    def test_ex25_zero_when_all_same(self):
        """全部同じ値なら std_dev = 0"""
        result = run_script("ex25.py", stdin="10\n10\n10\n")
        assert result.stdout.strip() in ("0.0", "0"), \
            f"ex25.py: 同じ値だけなら標準偏差は 0:\n{result.stdout!r}"

    def test_ex25_no_data_message(self):
        result = run_script("ex25.py", stdin="")
        assert "データがありません" in result.stdout

    def test_ex25_simple_values(self):
        """1, 2, 3 → 平均 2、母分散 = (1+0+1)/3 ≈ 0.667、std ≈ 0.816"""
        result = run_script("ex25.py", stdin="1\n2\n3\n")
        assert "0.81" in result.stdout, \
            f"ex25.py: 標準偏差 0.81... が出力されません:\n{result.stdout!r}"

    # --- ex26: 名前部分のみ抽出 ---
    def test_ex26_other_names(self):
        result = run_script("ex26.py", stdin="Taro 30\nHanako 25\n")
        out = result.stdout
        assert "Taro" in out
        assert "Hanako" in out
        assert "30" not in out
        assert "25" not in out

    # --- ex27: 境界値 400 ---
    def test_ex27_boundary_400(self):
        stdin = (
            "2026-05-01 09:00:00 /a 399\n"
            "2026-05-01 09:00:01 /b 400\n"
            "2026-05-01 09:00:02 /c 200\n"
        )
        result = run_script("ex27.py", stdin=stdin)
        out = result.stdout
        assert "/b" in out and "400" in out, \
            "ex27.py: ステータス 400 (>= 400) は出力されるべき"
        assert "/a" not in out, "ex27.py: 399 は出力されてはいけない"
        assert "/c" not in out

    # --- ex28: 別データで 404 件数 ---
    def test_ex28_multiple_404(self):
        stdin = (
            "x x /a 404\n"
            "x x /b 200\n"
            "x x /c 404\n"
            "x x /d 500\n"
        )
        result = run_script("ex28.py", stdin=stdin)
        out = result.stdout.strip()
        assert "2" in out, \
            f"ex28.py: 404 が 2 件のはず:\n{result.stdout!r}"
