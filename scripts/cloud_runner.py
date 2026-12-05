#!/usr/bin/env python3
"""Cloud-first build/check/render entrypoint, retaining the original HyperFrames engine.

Run from anywhere:
  python3 scripts/cloud_runner.py preflight --episode ep01-somerton
  python3 scripts/cloud_runner.py check --episode ep01-somerton
  python3 scripts/cloud_runner.py render --episode ep01-somerton --thumb-large "73년" --thumb-small "이름 없던 남자"
  python3 scripts/cloud_runner.py check --episode ep02-yiya-murano --allow-incomplete   # PR check of an episode in production

--allow-incomplete (check only): an episode that is still being made — placeholder scenes, the new_episode
scaffold script, an unfilled facts ledger — is built and HyperFrames-checked anyway, and those gaps are reported
as "incomplete" with render_ready=false instead of failing. Structural errors (bad ids, duplicate scenes, missing
files), build errors and check errors still fail. render never accepts it.

Output is in episodes/<ep>/renders/ plus episodes/<ep>/thumbnail/.
Rendering is NOT human or publication approval.
"""
import argparse
import ast
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
EPISODE_RE = re.compile(r"ep[0-9]{2,}-[a-z0-9]+(?:-[a-z0-9]+)*\Z")
HYPERFRAMES = ["npx", "--yes", "hyperframes@0.9.59"]


def episode_dir(slug: str) -> Path:
    if not EPISODE_RE.fullmatch(slug):
        raise ValueError("Invalid episode identifier (expected epNN-slug)")
    ep = (ROOT / "episodes" / slug).resolve()
    if not ep.is_dir() or ep.parent != (ROOT / "episodes").resolve():
        raise ValueError(f"Episode directory does not exist: {slug}")
    return ep


def inspect(ep: Path, allow_incomplete: bool = False) -> dict:
    incomplete = []

    def gap(message: str) -> None:
        if not allow_incomplete:
            raise ValueError(message)
        incomplete.append(message)

    needed = [
        "data/script.txt", "data/facts.md", "data/build_script.py",
        "scenes.py", "scenes_kit.py", "build.py", "package.json",
        "hyperframes.json", "thumbnail/make_thumb.py", "assets/fonts/BlackHanSans-Regular.ttf"
    ]
    missing_files = [p for p in needed if not (ep / p).is_file()]
    if missing_files:
        raise ValueError(f"Missing required files: {missing_files}")

    script = (ep / "data/script.txt").read_text(encoding="utf-8")
    scene_ids = [
        line[1:].strip() for line in script.splitlines()
        if line.startswith("@")
    ]
    if not scene_ids or any(not re.fullmatch(r"[a-z][a-z0-9_]*", s) for s in scene_ids):
        raise ValueError("No valid @scene identifiers in data/script.txt")
    if len(scene_ids) != len(set(scene_ids)):
        raise ValueError("Duplicate @scene identifiers")
    if "(장소)" in script or "19XX" in script or "(도입의" in script:
        gap("Scaffold placeholder script not replaced")

    tree = ast.parse((ep / "scenes.py").read_text(encoding="utf-8"))
    functions = {n.name for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}
    unimplemented = [name for name in scene_ids if name not in functions]
    if unimplemented:
        gap(f"Unimplemented scenes (would render placeholder): {unimplemented}")
    facts = (ep / "data/facts.md").read_text(encoding="utf-8")
    if "| 자막 | 근거 | 상태 |" not in facts or "(URL, 열람일)" in facts:
        gap("Incomplete facts.md evidence ledger")
    warnings = []
    unverified = [
        line.strip() for line in facts.splitlines()
        if line.startswith("|") and "⚠️" in line
    ]
    if unverified:
        warnings.append(f"{len(unverified)} evidence items still marked ⚠️")
    if "위키백과" in facts or "Wikipedia" in facts:
        warnings.append("Wikipedia is not primary-source verification; review all claims")
    if not (ep / "thumbnail/thumb.html").exists():
        warnings.append("No custom thumbnail scene; frame-based fallback will be used")

    return {
        "episode": ep.name,
        "scenes": len(scene_ids),
        "scene_ids": scene_ids,
        "unverified_evidence_rows": len(unverified),
        "warnings": warnings,
        "render_ready": not incomplete,
        "incomplete": incomplete,
        "human_review_required": True,
        "publication_approved": False
    }


def command(argv: list[str], cwd: Path) -> None:
    print("+", " ".join(argv), flush=True)
    subprocess.run(argv, cwd=cwd, check=True)


def build_and_check(ep: Path) -> None:
    command([sys.executable, "data/build_script.py"], ep)
    command([sys.executable, "build.py"], ep)
    command(HYPERFRAMES + ["check"], ep)


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(4 * 1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def probe_video(path: Path, expected_s: float) -> dict:
    if not path.is_file() or path.stat().st_size < 1024:
        raise ValueError(f"Missing/empty rendered video: {path}")
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "format=duration:stream=codec_type,codec_name,width,height",
         "-of", "json", str(path)],
        check=True, capture_output=True, text=True
    )
    data = json.loads(result.stdout)
    videos = [s for s in data.get("streams", []) if s.get("codec_type") == "video"]
    if not videos:
        raise ValueError("Rendered video has no video stream")
    first = videos[0]
    if (first.get("width"), first.get("height")) != (1920, 1080):
        raise ValueError("Video must be 1920x1080")
    duration = float(data["format"]["duration"])
    if abs(duration - expected_s) > 3:
        raise ValueError(f"Duration mismatch: actual {duration:.2f}s / expected {expected_s:.2f}s")
    return {
        "duration_seconds": round(duration, 2),
        "width": first["width"],
        "height": first["height"],
        "audio_streams": len([s for s in data["streams"] if s.get("codec_type") == "audio"]),
        "bytes": path.stat().st_size,
        "sha256": file_sha256(path)
    }


def thumbnail(ep: Path, at_second: float, large: str, small: str) -> tuple[str, list[str]]:
    warnings = []
    custom = ep / "thumbnail/thumb.html"
    if custom.is_file():
        try:
            command(["bash", str(ROOT / "scripts/thumbnail.sh"),
                     str(ep), large, small], ROOT)
            return "custom-3d-still", warnings
        except subprocess.CalledProcessError as exc:
            warnings.append(f"Custom thumbnail scene failed ({exc}); using MP4 frame")

    command([
        "ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y",
        "-ss", str(at_second), "-i", str(ep / "renders/final.mp4"),
        "-frames:v", "1", str(ep / "thumbnail/raw.png")
    ], ep)
    command([sys.executable, "thumbnail/make_thumb.py", large, small], ep)
    return "video-frame", warnings


def save_report(ep: Path, report: dict) -> None:
    out = ep / "renders"
    out.mkdir(exist_ok=True)
    (out / "cloud-report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["preflight", "check", "render"])
    parser.add_argument("--episode", default="ep01-somerton")
    parser.add_argument("--thumb-large", default=None)
    parser.add_argument("--thumb-small", default=None)
    parser.add_argument("--thumb-at", type=float, default=10)
    parser.add_argument("--quality", choices=["draft", "standard", "high"], default="standard")
    parser.add_argument("--workers", type=int, choices=range(1, 5), default=2)
    parser.add_argument("--allow-incomplete", action="store_true",
                        help="check only: report placeholder scenes / scaffold / unfilled facts instead of failing")
    args = parser.parse_args()
    if args.allow_incomplete and args.mode != "check":
        parser.error("--allow-incomplete is only for check (render and preflight stay strict)")
    try:
        ep = episode_dir(args.episode)
        report = inspect(ep, allow_incomplete=args.allow_incomplete)
        report["generated_at_utc"] = datetime.now(timezone.utc).isoformat()
        report["status"] = "preflight-passed"
        if args.mode in ("check", "render"):
            build_and_check(ep)
            report["status"] = "check-passed" if report["render_ready"] else "check-passed-incomplete"
        if args.mode == "render":
            large = args.thumb_large or ("73년" if ep.name == "ep01-somerton" else "실화 사건")
            small = args.thumb_small or ("이름 없던 남자" if ep.name == "ep01-somerton" else ep.name[5:][:16])
            output = ep / "renders/final.mp4"
            output.parent.mkdir(exist_ok=True)
            command(HYPERFRAMES + [
                "render", "--output", str(output), "--quality", args.quality,
                "--workers", str(args.workers)
            ], ep)
            expected = json.loads((ep / "data/script.json").read_text(encoding="utf-8"))["total"]
            report["video"] = probe_video(output, expected)
            at = min(max(args.thumb_at, 0), max(report["video"]["duration_seconds"] - 1, 0))
            method, warnings = thumbnail(ep, at, large, small)
            report["thumbnail_method"] = method
            report["warnings"].extend(warnings)
            for filename in ("thumb-notext.jpg", "thumb-text.jpg"):
                p = ep / "thumbnail" / filename
                if not p.is_file() or p.stat().st_size < 1024:
                    raise ValueError(f"Missing thumbnail {filename}")
            report["status"] = "render-complete-human-review-pending"
        save_report(ep, report)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        print(f"CLOUD_RUNNER_FAILED: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
