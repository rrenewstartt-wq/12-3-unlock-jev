"""Which episodes the PR check builds (scripts/changed_episodes.py)."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from changed_episodes import classify  # noqa: E402

EXISTING = {"ep01-somerton", "ep02-yiya-murano"}


class ClassifyTests(unittest.TestCase):
    def test_changed_episode_only(self):
        self.assertEqual(classify(["episodes/ep02-yiya-murano/scenes.py"], EXISTING), ["ep02-yiya-murano"])

    def test_docs_only_checks_nothing(self):
        paths = ["docs/script-formula.md", "STATUS.md", "data/topics/backlog.json", ".claude/agents/x.md"]
        self.assertEqual(classify(paths, EXISTING), [])

    def test_shared_code_adds_reference_episode(self):
        self.assertEqual(classify(["scripts/new_episode.py"], EXISTING), ["ep01-somerton"])
        self.assertEqual(classify([".github/workflows/mystery-cloud.yml"], EXISTING), ["ep01-somerton"])

    def test_episode_plus_shared(self):
        paths = ["episodes/ep02-yiya-murano/data/script.txt", "thumbkit/thumbkit.js"]
        self.assertEqual(classify(paths, EXISTING), ["ep01-somerton", "ep02-yiya-murano"])

    def test_deleted_episode_is_skipped(self):
        self.assertEqual(classify(["episodes/ep09-gone/build.py"], EXISTING), [])

    def test_episode_markdown_still_counts(self):
        self.assertEqual(classify(["episodes/ep02-yiya-murano/SPEC.md"], EXISTING), ["ep02-yiya-murano"])


if __name__ == "__main__":
    unittest.main()
