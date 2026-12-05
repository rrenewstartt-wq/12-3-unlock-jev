"""Check an episode script's structure against the benchmark's measured timing.

    python3 scripts/structure_check.py episodes/<ep> [--variant solved|open] [--json]

Reads episodes/<ep>/data/script.json (run data/build_script.py first) and reports where the script's
devices fall as a share of the runtime, next to the ranges measured on @unlock_kr's six videos
(data/benchmark/unlock_kr/summary.json, docs/benchmark-report.md "대본 시간표").

Variants (docs/script-formula.md):
  solved  해결된 사건 두 시점 구조 — 막힘(stall) → 전환(turn) → 신원 → 가해자 쪽 하루 전(rewind) → 판결 → 회수
  open    미해결·재판 중 사건 — 전환·되감기 없이 단서 질문을 이어 가고 남은 질문으로 끝

It flags, it does not rewrite. A device outside its range is a warning to read, not a rule to force:
3-minute test episodes compress the timeline and can sit outside the long-form ranges.
"""
import argparse
import json
import pathlib
import re
import sys

# Measured on @unlock_kr, 2026-12-04 (six videos). Shares of runtime.
TARGETS = {
    "first_question": (0.08, 0.20),     # 5 of 6 videos: 0.08-0.19
    "stall": (0.36, 0.47),              # 미궁 문장: 0.38, 0.46, 0.46
    "turn": (0.44, 0.52),               # 급전개 문장: 0.471, 0.475
    "rewind_solved": (0.55, 0.62),      # 가해자 쪽 하루 전: 0.59 (newest form)
    "rewind_early": (0.04, 0.13),       # older form: 되감기가 도입 직후 0.05-0.12
    "chars_per_min": (380, 435),        # 381-434
}
DEVICES = {
    "question": r"(까|니)\??\s*$|\?\s*$",
    "stall": r"미궁|묻히는가|묻히는 듯|멈춰 섰|끊겼|막다른",
    "turn": r"급전개|국면|전환점|뒤집|움직이기 시작",
    "rewind": r"하루 전|전날|되돌려|거슬러|그날 아침으로|그날 저녁으로",
    "later": r"조금 뒤|뒤에야|나중에 밝혀|곧 드러",
}
DATE_OPEN = re.compile(r"^\s*\d{4}\s*년")
NOUN = re.compile(r"[가-힣A-Za-z]{2,}")
STOP = set("그리고 하지만 그런데 그렇다면 그날 이날 그는 그녀 있었죠 있었습니다 없었습니다 했습니다 됩니다 합니다 것이 것은 사람 아무 지금도 아직".split())


def load(ep):
    f = ep / "data" / "script.json"
    if not f.exists():
        sys.exit(f"{f} 가 없습니다. 먼저: cd {ep} && python3 data/build_script.py")
    d = json.loads(f.read_text(encoding="utf-8"))
    caps = [c | {"scene": s["id"]} for s in d["scenes"] for c in s["captions"]]
    return d.get("total") or (caps[-1]["end"] if caps else 0), caps


def hits(caps, total, pat):
    return [round(c["start"] / total, 3) for c in caps if re.search(pat, c["text"])]


def callback_words(caps):
    """Words of the opening scene that come back in the last scene (소품 회수)."""
    first_scene, last_scene = caps[0]["scene"], caps[-1]["scene"]
    words = lambda cs: {w for c in cs for w in NOUN.findall(c["text"]) if w not in STOP}
    a = words([c for c in caps if c["scene"] == first_scene])
    b = words([c for c in caps if c["scene"] == last_scene])
    return sorted(a & b)


def within(v, rng):
    return v is not None and rng[0] <= v <= rng[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--variant", choices=["solved", "open"], default="solved")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    ep = pathlib.Path(a.episode)
    total, caps = load(ep)
    if not caps or not total:
        sys.exit("자막이 없습니다.")
    chars = sum(len(c["text"]) for c in caps)
    r = {k: hits(caps, total, p) for k, p in DEVICES.items()}
    r["chars_per_min"] = round(chars / (total / 60))
    r["opens_with_date"] = bool(DATE_OPEN.match(caps[0]["text"]))
    r["callback"] = callback_words(caps)
    r["runtime_s"] = round(total, 1)

    checks = []
    def check(name, ok, got, want, note=""):
        checks.append({"item": name, "ok": ok, "got": got, "want": want, "note": note})

    check("날짜 도입", r["opens_with_date"], caps[0]["text"][:24], "첫 자막이 연·월·일로 시작")
    fq = r["question"][0] if r["question"] else None
    check("첫 질문", within(fq, TARGETS["first_question"]), fq, TARGETS["first_question"])
    per_min = len(r["question"]) / (total / 60)
    check("질문 수", len(r["question"]) >= 3 and per_min <= 1.2, f'{len(r["question"])}개 ({per_min:.2f}/분)',
          "3개 이상, 분당 1.2개 이하", "벤치마크: 편당 2~8개(자동 자막 기준, 실제보다 적게 잡힘)")
    if a.variant == "solved":
        st = r["stall"][0] if r["stall"] else None
        tu = next((t for t in r["turn"] if t > 0.3), None)
        rw = next((t for t in r["rewind"] if t > 0.3), None) or (r["rewind"][0] if r["rewind"] else None)
        check("막힘(미궁) 문장", within(st, TARGETS["stall"]), st, TARGETS["stall"])
        check("전환(급전개) 문장", within(tu, TARGETS["turn"]), tu, TARGETS["turn"])
        check("되감기(하루 전)", within(rw, TARGETS["rewind_solved"]) or within(rw, TARGETS["rewind_early"]), rw,
              f'{TARGETS["rewind_solved"]} (최신형) 또는 {TARGETS["rewind_early"]} (초기형)')
        if st and tu:
            check("막힘 → 전환 순서", st < tu, f"{st} → {tu}", "막힘이 전환보다 앞")
    check("분당 글자", within(r["chars_per_min"], TARGETS["chars_per_min"]), r["chars_per_min"], TARGETS["chars_per_min"],
          "음성을 넣기 전에는 읽기 속도 추정치")
    check("소품 회수", bool(r["callback"]), ", ".join(r["callback"][:6]) or "-", "첫 장면 단어가 마지막 장면에 다시 나옴")

    if a.json:
        print(json.dumps({"measured": r, "checks": checks}, ensure_ascii=False, indent=1))
        return
    print(f"{ep.name}  {r['runtime_s']}초  변형={a.variant}")
    for c in checks:
        mark = "OK " if c["ok"] else "!! "
        note = f"  — {c['note']}" if c["note"] else ""
        print(f"{mark}{c['item']:<12} {str(c['got']):<28} 기준 {c['want']}{note}")
    print("질문 위치:", r["question"])
    if r["runtime_s"] < 420:
        print("참고: 7분 미만 시험편은 롱폼 시간표보다 압축돼 범위를 벗어날 수 있다.")
    bad = [c for c in checks if not c["ok"]]
    print(f"\n{len(checks) - len(bad)}/{len(checks)} 통과" + ("" if not bad else " — 벗어난 항목은 대본을 읽고 판단한다(억지로 맞추지 않는다)."))


if __name__ == "__main__":
    main()
