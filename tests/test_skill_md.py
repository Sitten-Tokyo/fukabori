"""SKILL.md の体裁（名前・参照ファイル・ローカル絶対パスの混入）を検査する。"""

import py_compile
import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "fukabori"
SKILL = SKILL_DIR / "SKILL.md"


def frontmatter(text):
    """先頭の --- で囲まれた部分を、行の並びのまま返す（YAML の本文は解釈しない）。"""
    if not text.startswith("---\n"):
        raise AssertionError("SKILL.md must start with a frontmatter block")
    end = text.index("\n---", 4)
    return text[4:end]


class SkillFileTests(unittest.TestCase):
    def setUp(self):
        self.text = SKILL.read_text(encoding="utf-8")

    def test_name_matches_directory(self):
        head = frontmatter(self.text)
        match = re.search(r"^name:\s*(\S+)\s*$", head, re.M)
        self.assertIsNotNone(match, "frontmatter に name がありません")
        self.assertEqual(match.group(1), SKILL_DIR.name)

    def test_description_is_a_nonempty_block(self):
        head = frontmatter(self.text)
        self.assertRegex(head, r"(?m)^description:\s*\|?\s*$")
        body = head.split("description:", 1)[1].splitlines()[1:]
        body = [line.strip() for line in body if line.strip()]
        self.assertTrue(body, "description が空です")
        self.assertIn("以下には使用しない", "\n".join(body), "使わない場面の行がありません")

    def test_referenced_files_exist(self):
        for kind, pattern in (("scripts", r"scripts/([A-Za-z0-9_.-]+\.py)"),
                              ("references", r"references/([A-Za-z0-9_.-]+\.md)")):
            for name in sorted(set(re.findall(pattern, self.text))):
                self.assertTrue((SKILL_DIR / kind / name).is_file(), f"{kind}/{name} がありません")

    def test_fanout_reference_is_linked(self):
        self.assertTrue((SKILL_DIR / "references" / "fanout.md").is_file())
        self.assertIn("references/fanout.md", self.text)

    def test_notice_is_shipped_with_the_skill(self):
        notice = (SKILL_DIR / "NOTICE.md").read_text(encoding="utf-8")
        self.assertIn("imozuru", notice)
        self.assertIn("Apache", notice)

    def test_no_local_absolute_paths(self):
        files = [SKILL] + sorted((SKILL_DIR / "references").glob("*.md"))
        for path in files:
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("/Users/", text, f"{path.name} にローカルの絶対パスが入っています")
            self.assertNotIn("~/.agents", text, f"{path.name} にローカルの置き場が入っています")

    def test_scripts_compile(self):
        with tempfile.TemporaryDirectory() as tmp:
            for script in sorted((SKILL_DIR / "scripts").glob("*.py")):
                with self.subTest(script=script.name):
                    py_compile.compile(str(script), cfile=str(Path(tmp) / (script.stem + ".pyc")), doraise=True)


if __name__ == "__main__":
    unittest.main()
