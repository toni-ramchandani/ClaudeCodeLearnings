"""Integration checks for disposable workspace boundaries and evidence capture."""

import shutil
import tempfile
import unittest
from pathlib import Path

from lab import PRODUCT, check, git, prepare


class WorkshopTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.lab = Path(temp.name) / "candidate with spaces"
        prepare(self.lab)

    def test_rehearsal(self):
        self.assertFalse(git(self.lab, "remote"))
        with self.assertRaises(FileExistsError):
            prepare(self.lab)
        self.assertEqual(check(self.lab, False), 1)
        shutil.copyfile(PRODUCT / "starter/model.mjs", self.lab / "model.mjs")
        with self.assertRaisesRegex(ValueError, "clean workspace"):
            check(self.lab, True)
        git(self.lab, "add", "model.mjs")
        git(self.lab, "-c", "user.name=Lab", "-c", "user.email=lab@example.invalid",
            "commit", "-m", "Compare revision for every check")
        self.assertEqual(check(self.lab, True), 0)

    def test_scope(self):
        extra = self.lab / "accidental.txt"
        extra.write_text("untracked", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Unexpected files"):
            check(self.lab, False)
        extra.unlink()
        (self.lab / "fixtures.mjs").write_text("changed", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "only model.mjs"):
            check(self.lab, False)
        git(self.lab, "add", "fixtures.mjs")
        with self.assertRaisesRegex(ValueError, "staged"):
            check(self.lab, False)


if __name__ == "__main__":
    unittest.main()
