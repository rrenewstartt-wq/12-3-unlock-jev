"""script.txt -> script.json (scene and caption timings by reading speed)."""
import json, pathlib
here = pathlib.Path(__file__).parent
scenes = []; cur = None
for l in (here / "script.txt").read_text(encoding="utf-8").splitlines():
    if not l or l.startswith("#"): continue
    if l.startswith("@"):
        cur = {"id": l[1:], "captions": []}; scenes.append(cur); continue
    cur["captions"].append(l)
t = 0.4
for i, s in enumerate(scenes):
    s["start"] = 0.0 if i == 0 else None
    caps = []
    for c in s["captions"]:
        n = len(c.replace(" ", ""))
        d = round(max(2.1, 0.6 + 0.13 * n), 2)
        caps.append({"text": c, "start": round(t, 2), "end": round(t + d, 2)})
        t += d + 0.2
    t += 0.5
    s["captions"] = caps; s["end"] = round(t, 2)
scenes[-1]["end"] = round(t + 2.5, 2)
for i in range(1, len(scenes)): scenes[i]["start"] = scenes[i - 1]["end"]
total = scenes[-1]["end"]
(here / "script.json").write_text(json.dumps({"total": total, "scenes": scenes}, ensure_ascii=False, indent=1), encoding="utf-8")
for s in scenes: print(f'{s["id"]:9} {s["start"]:7.2f} {s["end"]:7.2f} {s["end"]-s["start"]:5.1f}s {len(s["captions"])}')
print("total", total)
