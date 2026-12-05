"""Collect a reference channel's public data and summarise its format.

    python3 scripts/benchmark.py @unlock_kr [--limit 30]                 # yt-dlp (봇 확인이 뜨면 막힘)
    python3 scripts/benchmark.py @unlock_kr --source supadata            # Supadata API (시각 포함 자막)

Supadata needs SUPADATA_API_KEY in the environment, unless a proxy injects the key (Claude cloud sessions).
With --source supadata the summary also gets per-video timing: where the questions, the turn
("급전개"), the rewind ("하루 전") and the music cues fall, as a share of the runtime.

Writes data/benchmark/<handle>/summary.json (committed: numbers and patterns only) and
data/benchmark/<handle>/raw/ (not committed: metadata, transcripts, thumbnails and storyboard sheets,
which belong to the channel and are for viewing only). No video files are downloaded.
"""
import argparse
import json
import os
import pathlib
import re
import shutil
import statistics
import subprocess
import time
import urllib.parse
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent.parent
TITLE_PATTERNS = {
    "N년만에 풀린/밝혀진": r"\d+\s*년\s*만에",
    "역사상 가장 ~한": r"역사상\s*가장",
    "실제로 존재했던": r"실제로\s*존재했던",
    "국가명 포함": r"(일본|미국|한국|중국|영국|호주|독일|프랑스|러시아|세르비아|이탈리아)",
    "미제/미스터리 단어": r"(미제|미스터리|미스테리|미해결)",
    "반전/뒤흔든": r"(반전|뒤흔든)",
}


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def clean_vtt(path):
    out, prev = [], None
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = line.strip()
        if not line or "-->" in line or line.startswith(("WEBVTT", "Kind:", "Language:")) or line.isdigit():
            continue
        line = re.sub(r"<[^>]+>", "", line).replace("&gt;", ">").replace("&amp;", "&")
        if line != prev:
            out.append(line)
            prev = line
    return " ".join(out)


def transcript_stats(text, minutes):
    sent = [s for s in re.split(r"(?<=[.?!])\s+|(?<=다)\s+|(?<=죠)\s+", text) if s.strip()]
    ends = {"~습니다/~ㅂ니다": len(re.findall(r"(습니다|ㅂ니다|입니다)[.\s]", text)), "~죠": len(re.findall(r"죠[.\s]", text)),
            "질문형(~까?)": len(re.findall(r"까\?|을까|일까", text))}
    return {
        "chars": len(text),
        "chars_per_min": round(len(text) / minutes) if minutes else None,
        "sentences": len(sent),
        "endings": ends,
        "opens_with_date": bool(re.match(r"^\s*\d{4}년", text)),
        "has_rewind_line": bool(re.search(r"(되돌려|거슬러)\s*(보겠습니다|올라가)", text)),
    }


SUPADATA = "https://api.supadata.ai/v1/youtube/"
# Script devices, found in all six @unlock_kr videos (2026-12). Positions are share of runtime.
DEVICES = {
    "turn": r"급전개|국면을 맞|전환점",                 # "이 사건은 급전개를 맞이합니다"
    "rewind": r"하루 전|되돌려|거슬러",                  # "그 답은 사건 하루 전에 있었습니다"
    "stall": r"미궁 속에|묻히는가 싶|빠지는 듯",        # "사건은 그대로 미궁 속에 묻히는가 싶었죠"
    "later": r"조금 뒤에|뒤에야 드러|나중에 밝혀",       # 답을 미뤄 두는 예고
}


def supa(path, **params):
    url = SUPADATA + path + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"x-api-key": os.environ.get("SUPADATA_API_KEY", "proxy-injected")})
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "ignore")
            if e.code == 429 or "limit-exceeded" in body:
                time.sleep(4 * (attempt + 1))
                continue
            raise SystemExit(f"Supadata {path} {e.code}: {body[:200]}")
    raise SystemExit(f"Supadata {path}: 요청 한도 초과가 계속됩니다. 잠시 뒤 다시 실행하세요.")


def timing_stats(segments, duration):
    """Where the script's devices sit, as a share (0-1) of the runtime."""
    if not segments or not duration:
        return None
    pct = lambda ms: round(ms / 1000 / duration, 3)
    q = [pct(s["offset"]) for s in segments if "?" in s["text"]]
    out = {"question_pcts": q, "first_question_pct": q[0] if q else None, "questions": len(q)}
    for k, pat in DEVICES.items():
        hits = [pct(s["offset"]) for s in segments if re.search(pat, s["text"])]
        out[k + "_pcts"] = hits
    music = [pct(s["offset"]) for s in segments if "[음악]" in s["text"]]
    out["music_cues"] = len(music)
    out["first_music_pct"] = music[0] if music else None
    return out


def collect_supadata(handle, raw, limit):
    """Video list, metadata, timed Korean transcripts and thumbnails, into raw/ (not committed)."""
    ids = supa("channel/videos", id="@" + handle, type="video", limit=limit).get("videoIds", [])
    for vid in ids:
        meta_f, tr_f = raw / f"{vid}.supadata.json", raw / f"{vid}.transcript.json"
        if not meta_f.exists():
            meta_f.write_text(json.dumps(supa("video", id=vid), ensure_ascii=False), encoding="utf-8")
            time.sleep(2)
        if not tr_f.exists():
            tr_f.write_text(json.dumps(supa("transcript", videoId=vid, lang="ko"), ensure_ascii=False), encoding="utf-8")
            time.sleep(2)
        jpg = raw / f"{vid}.jpg"
        if not jpg.exists():
            try:
                urllib.request.urlretrieve(f"https://i.ytimg.com/vi/{vid}/maxresdefault.jpg", jpg)
            except Exception:
                pass
    return ids


def summarise_supadata(raw):
    videos = []
    for f in sorted(raw.glob("*.supadata.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        vid = d["id"]
        tr = raw / f"{vid}.transcript.json"
        segs = json.loads(tr.read_text(encoding="utf-8")).get("content") or [] if tr.exists() else []
        segs = segs if isinstance(segs, list) else []
        text = re.sub(r"\s+", " ", " ".join(s["text"] for s in segs).replace("[음악]", "")).strip()
        if text:
            (raw / f"{vid}.txt").write_text(text, encoding="utf-8")
        dur = d.get("duration") or 0
        title = d.get("title") or ""
        videos.append({
            "id": vid, "title": title, "upload_date": (d.get("uploadDate") or "")[:10].replace("-", ""), "duration_s": dur,
            "views": d.get("viewCount"), "likes": d.get("likeCount"), "comments": d.get("commentCount"),
            "tags": d.get("tags") or [],
            "title_patterns": [k for k, p in TITLE_PATTERNS.items() if re.search(p, title)],
            "transcript": transcript_stats(text, dur / 60) if text else None,
            "timing": timing_stats(segs, dur),
        })
    return videos


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("handle")
    ap.add_argument("--limit", type=int, default=30)
    ap.add_argument("--offline", action="store_true", help="수집 없이 raw/ 에 있는 자료만 다시 요약")
    ap.add_argument("--source", choices=["yt-dlp", "supadata"], default="yt-dlp")
    a = ap.parse_args()
    handle = a.handle.lstrip("@")
    base = HERE / "data" / "benchmark" / handle
    raw = base / "raw"
    raw.mkdir(parents=True, exist_ok=True)
    if a.source == "supadata":
        if not a.offline:
            collect_supadata(handle, raw, a.limit)
        return write_summary(handle, base, raw, {"name": handle}, summarise_supadata(raw))
    url = f"https://www.youtube.com/@{handle}/videos"
    r = None if a.offline else run(["yt-dlp", "--skip-download", "--write-info-json", "--write-thumbnail", "--convert-thumbnails", "jpg",
             "--write-auto-subs", "--write-subs", "--sub-langs", "ko.*", "--sub-format", "vtt",
             "--playlist-end", str(a.limit), "-o", str(raw / "%(id)s.%(ext)s"), url])
    if r is not None and r.returncode != 0 and "Sign in to confirm" in (r.stderr or ""):
        print("경고: YouTube 가 봇 확인을 요구해 일부만 수집됐습니다. 우회하지 말고 나중에 다시 시도하세요. raw/ 에 있는 자료로 요약합니다.")
    channel, videos = {}, []
    for f in sorted(raw.glob("*.info.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        if d.get("_type") == "playlist":
            channel = {"name": d.get("channel"), "followers": d.get("channel_follower_count"), "id": d.get("channel_id")}
            continue
        vid = d["id"]
        subs = sorted(raw.glob(f"{vid}.ko*.vtt"))
        text = clean_vtt(subs[0]) if subs else ""
        if text:
            (raw / f"{vid}.txt").write_text(text, encoding="utf-8")
        # Storyboard: fetch the largest sheet set's first 4 images (scene grammar, not the video).
        sb = [x for x in d.get("formats", []) if str(x.get("format_id", "")).startswith("sb")]
        if sb and not a.offline and not list(raw.glob(f"{vid}.sb*.webp")):
            best = max(sb, key=lambda x: x.get("width") or 0)
            for i, frag in enumerate(best.get("fragments", [])[:4]):
                try:
                    urllib.request.urlretrieve(frag["url"], raw / f"{vid}.sb{i}.webp")
                except Exception:
                    pass
        minutes = (d.get("duration") or 0) / 60
        videos.append({
            "id": vid, "title": d.get("title"), "upload_date": d.get("upload_date"), "duration_s": d.get("duration"),
            "views": d.get("view_count"), "likes": d.get("like_count"), "comments": d.get("comment_count"),
            "tags": d.get("tags") or [], "width": d.get("width"), "height": d.get("height"),
            "title_patterns": [k for k, p in TITLE_PATTERNS.items() if re.search(p, d.get("title") or "")],
            "transcript": transcript_stats(text, minutes) if text else None,
        })
    write_summary(handle, base, raw, channel, videos)


def write_summary(handle, base, raw, channel, videos):
    if not videos:
        raise SystemExit("요약할 영상이 없습니다. raw/ 가 비었거나 수집이 막혔습니다. 기존 summary.json 은 그대로 둡니다.")
    videos.sort(key=lambda v: v["upload_date"] or "")
    old = base / "summary.json"
    if old.exists() and not channel.get("followers"):
        channel = json.loads(old.read_text(encoding="utf-8")).get("channel") or channel
    views = [v["views"] for v in videos if v["views"]]
    summary = {
        "handle": "@" + handle, "channel": channel, "count": len(videos),
        "views": {"median": statistics.median(views) if views else None, "max": max(views) if views else None},
        "duration_s": {"median": statistics.median([v["duration_s"] for v in videos if v["duration_s"]]) if videos else None},
        "title_pattern_counts": {k: sum(k in v["title_patterns"] for v in videos) for k in TITLE_PATTERNS},
        "videos": videos,
    }
    (base / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    # Contact sheets for a person or Claude to look at (raw, not committed).
    thumbs = sorted(t for t in raw.glob("*.jpg") if not t.name.startswith(("UC", "thumbs-sheet")))
    if thumbs and shutil.which("ffmpeg"):
        n = min(len(thumbs), 8)
        ins = sum([["-i", str(t)] for t in thumbs[:n]], [])
        cols = 4 if n >= 4 else n
        rows = (n + cols - 1) // cols
        fil = "".join(f"[{i}]scale=480:270[s{i}];" for i in range(n))
        fil += "".join(f"[s{i}]" for i in range(n)) + f"xstack=inputs={n}:layout=" + "|".join(
            f"{(i % cols) * 480}_{(i // cols) * 270}" for i in range(n)) if n > 1 else "[0]scale=480:270"
        run(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", fil, str(raw / "thumbs-sheet.jpg")])
    print(f"{len(videos)} videos → {base / 'summary.json'}")
    for v in videos:
        t = v["transcript"] or {}
        tm = v.get("timing") or {}
        extra = f'  질문 {tm.get("questions")}개(첫 {tm.get("first_question_pct")}) 급전개 {tm.get("turn_pcts")}' if tm else ""
        print(f'- {v["upload_date"]} {v["views"] or 0:>9,} {v["duration_s"]:>5}s {t.get("chars_per_min", "-")}자/분  {v["title"]}{extra}')


if __name__ == "__main__":
    main()
