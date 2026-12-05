"""Offline preflight regression tests for cloud-first mystery pipeline."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import cloud_runner as runner  # noqa: E402


REQUIRED = (
    "data/script.txt", "data/facts.md", "data/build_script.py",
    "scenes.py", "scenes_kit.py", "build.py", "package.json",
    "hyperframes.json", "thumbnail/make_thumb.py",
    "assets/fonts/BlackHanSans-Regular.ttf"
)


def fake_episode(root):
    ep = root / "ep02-example"
    for rel in REQUIRED:
        p = ep / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("stub\n", encoding="utf-8")
    (ep / "data/script.txt").write_text("@opening\n실제 사건의 시작\n@ending\n사건은 아직 끝나지 않았습니다\n", encoding="utf-8")
    (ep / "data/facts.md").write_text(
        "# Evidence\n| 자막 | 근거 | 상태 |\n|---|---|---|\n"
        "| 실제 사건의 시작 | 정부 공식 기록 | ✅ |\n", encoding="utf-8"
    )
    (ep / "scenes.py").write_text(
        "def opening(sid,dur,q): pass\ndef ending(sid,dur,q): pass\n", encoding="utf-8"
    )
    return ep


class CloudRunnerTests(unittest.TestCase):
    def test_real_ep01_has_implemented_scenes(self):
        ep = runner.episode_dir("ep01-somerton")
        report = runner.inspect(ep)
        self.assertEqual(report["scenes"], 10)
        self.assertTrue(report["human_review_required"])
        self.assertFalse(report["publication_approved"])

    def test_reject_path_traversal_and_invalid_names(self):
        for name in ("../outside", "ep01-../../bad", "EP01-example", "ep01-example;rm"):
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    runner.episode_dir(name)

    def test_preflight_accepts_completed_synthetic_episode(self):
        with tempfile.TemporaryDirectory() as td:
            ep = fake_episode(Path(td))
            result = runner.inspect(ep)
            self.assertEqual(result["scene_ids"], ["opening", "ending"])
            self.assertIn("No custom thumbnail scene", " ".join(result["warnings"]))

    def test_reject_placeholder_scene_function(self):
        with tempfile.TemporaryDirectory() as td:
            ep = fake_episode(Path(td))
            (ep / "scenes.py").write_text("def opening(sid,dur,q): pass\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Unimplemented scenes"):
                runner.inspect(ep)

    def test_reject_script_scaffold_text(self):
        with tempfile.TemporaryDirectory() as td:
            ep = fake_episode(Path(td))
            (ep / "data/script.txt").write_text("@opening\n19XX년 1월 1일\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "placeholder"):
                runner.inspect(ep)

    def test_warns_about_unverified_facts(self):
        with tempfile.TemporaryDirectory() as td:
            ep = fake_episode(Path(td))
            (ep / "data/facts.md").write_text(
                "| 자막 | 근거 | 상태 |\n|---|---|---|\n"
                "| 사실 | 위키백과 요약 | ⚠️ |\n"
                "출처: 위키백과\n", encoding="utf-8"
            )
            report = runner.inspect(ep)
            self.assertEqual(report["unverified_evidence_rows"], 1)
            self.assertTrue(any("primary-source" in x for x in report["warnings"]))

    def test_reject_duplicate_scenes(self):
        with tempfile.TemporaryDirectory() as td:
            ep = fake_episode(Path(td))
            (ep / "data/script.txt").write_text("@opening\nA\n@opening\nB\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Duplicate"):
                runner.inspect(ep)

    def test_allow_incomplete_reports_gaps_instead_of_failing(self):
        with tempfile.TemporaryDirectory() as td:
            ep = fake_episode(Path(td))
            (ep / "scenes.py").write_text("def opening(sid,dur,q): pass\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Unimplemented"):
                runner.inspect(ep)
            report = runner.inspect(ep, allow_incomplete=True)
            self.assertFalse(report["render_ready"])
            self.assertTrue(any("ending" in x for x in report["incomplete"]))

    def test_allow_incomplete_still_rejects_structural_errors(self):
        with tempfile.TemporaryDirectory() as td:
            ep = fake_episode(Path(td))
            (ep / "data/script.txt").write_text("@opening\nA\n@opening\nB\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Duplicate"):
                runner.inspect(ep, allow_incomplete=True)

    def test_complete_episode_is_render_ready(self):
        with tempfile.TemporaryDirectory() as td:
            report = runner.inspect(fake_episode(Path(td)))
            self.assertTrue(report["render_ready"])
            self.assertEqual(report["incomplete"], [])


if __name__ == "__main__":
    unittest.main()
