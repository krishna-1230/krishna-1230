import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from shutil import copy
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import tictactoe as ttt  # noqa: E402


def state(board="         ", **extra):
    return {**ttt.new_state(), "board": list(board), **extra}


class Rules(unittest.TestCase):
    def test_every_line_wins(self):
        for line in ttt.LINES:
            for mark in "XO":
                board = [mark if i in line else " " for i in range(9)]
                self.assertEqual(ttt.outcome(board), mark)

    def test_full_board_is_a_draw(self):
        self.assertEqual(ttt.outcome(list("XOXXOOOXX")), "draw")
        self.assertIsNone(ttt.outcome(list("XOXXOOOX ")))

    def test_ai_without_mistakes_never_loses(self):
        """Walk every game a human could play."""
        def walk(board):
            for i in range(9):
                if board[i] != " ":
                    continue
                after = board[:]
                after[i] = "X"
                self.assertNotEqual(ttt.outcome(after), "X", after)
                if ttt.outcome(after) is None:
                    after[ttt.ai_move(after)] = "O"
                    if ttt.outcome(after) is None:
                        walk(after)

        with mock.patch.object(ttt, "MISTAKE_RATE", 0), mock.patch.object(ttt.random, "choice", lambda moves: moves[0]):
            walk([" "] * 9)


class Moves(unittest.TestCase):
    def test_move_gets_an_answer(self):
        s = state()
        self.assertIsInstance(ttt.play(s, "ttt|move|5", "octocat"), str)
        self.assertEqual((s["board"].count("X"), s["board"].count("O")), (1, 1))

    def test_human_win_is_recorded_and_board_cleared(self):
        s = state("XX OO    ")
        self.assertIn("beat the AI", ttt.play(s, "ttt|move|3", "octocat"))
        self.assertEqual(s["players"], {"octocat": 1})
        self.assertEqual((s["game"], s["stats"]["human"], s["board"]), (2, 1, [" "] * 9))

    def test_rejected_input_changes_nothing(self):
        for title in ["ttt|move|1", "ttt|move|0", "ttt|move|10", "ttt|move|5; rm -rf /", "ttt|", "ttt|move|٣"]:
            s = state("X   O    ")
            before = json.dumps(s)
            self.assertIsInstance(ttt.play(s, title, "octocat"), tuple, title)
            self.assertEqual(json.dumps(s), before)

    def test_reset(self):
        s = state("X   O    ")
        self.assertIsInstance(ttt.play(s, "ttt|new", "octocat"), str)
        self.assertEqual(s["board"], [" "] * 9)
        self.assertIsInstance(ttt.play(s, "ttt|new", "octocat"), tuple)  # nothing to reset


class EndToEnd(unittest.TestCase):
    def run_bot(self, title, player, readme="top\n<!-- TTT:START -->old<!-- TTT:END -->\nbottom\n"):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            (tmp / "scripts").mkdir()
            copy(ROOT / "scripts" / "tictactoe.py", tmp / "scripts")
            (tmp / "README.md").write_text(readme, encoding="utf-8")
            run = subprocess.run([sys.executable, "scripts/tictactoe.py"], cwd=tmp, capture_output=True, encoding="utf-8",
                                 env={**os.environ, "ISSUE_TITLE": title, "PLAYER": player})
            return run, (tmp / "README.md").read_text(encoding="utf-8")

    def test_board_lands_between_the_markers(self):
        run, readme = self.run_bot("ttt|move|5", "octocat")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn("Back to the board", run.stdout)
        self.assertTrue(readme.startswith("top\n") and readme.endswith("\nbottom\n"))
        self.assertIn('alt="X on square 5"', readme)
        self.assertEqual(readme.count("Play square"), 7)

    def test_bad_player_name_is_refused(self):
        run, readme = self.run_bot("ttt|move|5", "<script>")
        self.assertIn("Couldn't identify", run.stdout)
        self.assertIn("old", readme)

    def test_missing_markers_fail_loudly(self):
        run, _ = self.run_bot("ttt|move|5", "octocat", "no markers here\n")
        self.assertNotEqual(run.returncode, 0)


class Assets(unittest.TestCase):
    def test_readme_images_exist(self):
        import re
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        paths = set(re.findall(r'(?:src|srcset)="(assets/[^"]+)"', readme))
        self.assertTrue(paths)
        self.assertEqual([p for p in sorted(paths) if not (ROOT / p).exists()], [])


if __name__ == "__main__":
    unittest.main()
