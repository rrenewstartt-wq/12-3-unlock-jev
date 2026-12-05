"""돈을 맡긴 세 여자가 차례로 숨졌는데 1심이 무죄였던 이유 — scene bodies. Shared helpers come from scenes_kit.py.

One function per @scene id in data/script.txt: def <id>(sid, dur, q) -> HTML (q[i] = local start of caption i).
Ids without a function yet fall back to `placeholder`, so the build always works; replace each one.
Rules: ../../docs/visual-style.md (look and diagram rules), SPEC.md.
"""
from scenes_kit import *  # noqa: F401,F403
from scenes_kit import AMBER, INK, GROUND, BOARD, wrap, clip, scene3d, cam_shots, person_card  # noqa: F401

LY = 1.7  # landing height in assets/lib/monserrat.js


def placeholder(sid, dur, q):
    markup = f"""    {clip(sid + '-ph', 0, dur, 'ph', '<b class="disp">' + sid + '</b><span>장면을 만들어 주세요</span>')}"""
    css = """    .ph { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; }
    .ph b { font-size: 120px; font-weight: 400; color: #F0A23B; } .ph span { font-size: 40px; margin-top: 16px; }"""
    script = f"""    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#{sid}-ph b", {{ opacity: 0.4 }}, {{ opacity: 1, duration: 0.4 }}, 0);
    window.__timelines["{sid}"] = tl;"""
    return wrap(sid, dur, css, markup, script)


# ---------------------------------------------------------------- 1 도입: 3월 24일, 계단 (monserrat.js)

STAMP_CSS = """
    .stamp { position: absolute; left: 96px; top: 150px; font-size: 112px; line-height: 1; color: #F3F0EA; background: rgba(20,22,25,.62); padding: 26px 36px 30px; }
    .stamp small { display: block; font-family: "Gothic A1", sans-serif; font-size: 40px; margin-top: 18px; color: #F3F0EA; }
    .place { position: absolute; right: 96px; top: 150px; text-align: right; font-family: "Black Han Sans"; font-size: 80px; color: #F3F0EA; background: rgba(20,22,25,.62); padding: 26px 36px 30px; }
    .place small { display: block; font-family: "Gothic A1", sans-serif; font-size: 32px; margin-top: 14px; opacity: .85; }
    .lbl { position: absolute; padding: 14px 24px 18px; background: rgba(20,22,25,.82); border-left: 8px solid #F0A23B; }
    .lbl b { display: block; font-family: "Black Han Sans"; font-weight: 400; font-size: 50px; color: #F3F0EA; }
    .lbl span { display: block; font-size: 30px; color: #E9E5DD; margin-top: 4px; }"""


def stairs(sid, dur, q):
    cam = cam_shots([
        # crane down from the street-door end of the hall toward the stairs
        (0, [1.45, 2.7, 5.7], [0.2, 2.0, -3.2], 40, [1.2, 1.85, 4.5], [0.2, 1.85, -3.2]),
        # low in the hall, looking up at the landing and its bare bulb
        (q[1], [-1.6, 0.55, 3.3], [0.2, 3.0, -3.6], 36, [-1.35, 0.7, 2.4], [0.2, 3.1, -3.6]),
        # tracking up beside the flight, railing in the foreground
        (q[2], [-1.9, 1.0, 0.9], [0.4, 1.1, -1.0], 38, [-1.9, 1.75, -0.7], [0.4, 1.95, -2.6]),
        # high over the stairs: the landing far below, the woman seen from afar
        (q[3], [1.0, 3.7, 1.6], [0.0, 1.75, -3.1], 30, [0.9, 3.55, 0.9], [0.0, 1.75, -3.1]),
        # from the hall: the neighbours' doors open on the landing
        (q[4], [0.95, 1.3, 2.8], [0.0, 2.6, -3.6], 34, [0.7, 1.45, 1.8], [0.0, 2.65, -3.6]),
    ], dur)
    opts = f'{{ camera: {cam}, show: {{ fallen: true, neighbors: true }}, cues: {{ doorsOpen: {q[4] + 0.4} }} }}'
    overlay = f"""    {clip('st-date', q[0], q[2] - q[0] - 0.2, 'stamp disp', '1979.03.24<small>토요일</small>')}
    {clip('st-place', q[1], q[2] - q[1] - 0.2, 'place', '몬세라트<small>아르헨티나 부에노스아이레스</small>')}"""
    tweens = f"""    tl.fromTo("#st-date", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.6, ease: "power3.out" }}, {q[0]});
    tl.to("#st-date", {{ opacity: 0, duration: 0.3, ease: "power2.in" }}, {q[2] - 0.55});
    tl.fromTo("#st-place", {{ opacity: 0, clipPath: "inset(0 0 0 100%)" }}, {{ opacity: 1, clipPath: "inset(0 0 0 0%)", duration: 0.7, ease: "power3.out" }}, {q[1]});
    tl.to("#st-place", {{ opacity: 0, duration: 0.3, ease: "power2.in" }}, {q[2] - 0.55});"""
    return scene3d(sid, dur, "monserrat", "createMonserrat", opts, overlay, tweens, STAMP_CSS)


def visitor(sid, dur, q):
    # She comes in from the street, stops in the hall (package close-ups), then walks to the foot of the stairs.
    path = f"[[0.7, 0.0, 6.7], [2.6, 0.05, 4.7], [{q[3]}, 0.05, 4.7], [{q[3] + 2.9}, 0.42, 1.45]]"
    cam = cam_shots([
        # from inside the hall: the street door opens, she comes in against the daylight
        (0, [0.4, 1.4, 1.5], [0.0, 1.3, 6.0], 36, [0.35, 1.35, 2.3], [0.0, 1.25, 6.0]),
        # the parcel at her side
        (q[1], [1.45, 1.3, 3.1], [0.1, 0.95, 4.7], 34, [1.3, 1.25, 3.4], [0.1, 0.95, 4.7]),
        (q[2], [1.0, 1.0, 3.72], [0.25, 0.62, 4.7], 30, [0.9, 0.95, 3.88], [0.25, 0.62, 4.7]),
        # over her shoulder: the stairs and the landing ahead
        (q[3], [-0.55, 1.65, 6.1], [0.2, 1.9, -3.0], 34, [-0.4, 1.6, 5.2], [0.2, 1.9, -3.0]),
        # wide from the side as she reaches the stairs
        (q[4], [1.95, 1.3, 3.2], [0.2, 1.05, 0.2], 36, [1.8, 1.4, 2.6], [0.2, 1.1, 0.0]),
        # the parcel again, at the foot of the stairs
        (q[5], [1.55, 1.1, 0.3], [0.55, 0.7, 1.45], 30, [1.38, 1.04, 0.48], [0.55, 0.68, 1.45]),
    ], dur)
    opts = (f'{{ camera: {cam}, show: {{ fallen: true, neighbors: true, visitor: true }}, visitor: {{ path: {path} }}, '
            f'cues: {{ door: 0.3, doorsOpen: -10, glow: {q[1] + 0.3} }} }}')
    rel = (f'<div class="rel-a">{person_card(150, 190, "#E9E5DD", 3)}<b>쓰러진 사람</b></div>'
           f'<div class="rel-line"><span class="disp">육촌</span></div>'
           f'<div class="rel-b">{person_card(150, 190, AMBER, 3)}<b>꾸러미를 든 여자</b></div>')
    overlay = f"""    {clip('vi-pkg', q[2] + 0.2, q[3] - q[2] - 0.4, 'lbl', '<b>집에서 만든 과자</b><span>종이 꾸러미</span>', style='left:1250px;top:560px')}
    {clip('vi-rel', q[4] + 0.1, q[5] - q[4] - 0.3, 'rel', rel)}"""
    css = STAMP_CSS + """
    .rel { position: absolute; right: 96px; top: 140px; display: flex; align-items: center; gap: 18px; padding: 30px 36px 26px; background: rgba(20,22,25,.86); }
    .rel-a, .rel-b { width: 260px; text-align: center; }
    .rel svg { display: block; margin: 0 auto 14px; }
    .rel b { font-size: 32px; font-weight: 500; color: #F3F0EA; }
    .rel-line { position: relative; width: 170px; height: 4px; background: #E9E5DD; margin-top: -50px; }
    .rel-line span { position: absolute; left: 50%; top: -74px; transform: translateX(-50%); font-size: 54px; color: #F0A23B; white-space: nowrap; }"""
    tweens = f"""    tl.fromTo("#vi-pkg", {{ opacity: 0, x: 30 }}, {{ opacity: 1, x: 0, duration: 0.5, ease: "power3.out" }}, {q[2] + 0.2});
    tl.to("#vi-pkg", {{ opacity: 0, duration: 0.25 }}, {q[3] - 0.45});
    tl.fromTo("#vi-rel .rel-a", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.45, ease: "power3.out" }}, {q[4] + 0.1});
    tl.fromTo("#vi-rel .rel-line", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power2.out" }}, {q[4] + 0.5});
    tl.fromTo("#vi-rel .rel-b", {{ opacity: 0, x: 20 }}, {{ opacity: 1, x: 0, duration: 0.45, ease: "power3.out" }}, {q[4] + 0.8});
    tl.to("#vi-rel", {{ opacity: 0, duration: 0.25 }}, {q[5] - 0.45});"""
    return scene3d(sid, dur, "monserrat", "createMonserrat", opts, overlay, tweens, css)


QUOTE_CSS = """
    .qcard { position: absolute; left: 50%; top: 120px; width: 1500px; margin-left: -750px; padding: 54px 70px 44px;
      background: rgba(14,15,17,.9); border-left: 10px solid #F0A23B; }
    .qcard p { font-family: "Black Han Sans"; font-weight: 400; font-size: 76px; line-height: 1.22; color: #F3F0EA; }
    .qcard p + p { margin-top: 10px; }
    .qcard .src { display: block; margin-top: 30px; font-size: 32px; color: #E9E5DD; }
    .qcard .src b { font-weight: 500; color: #F0A23B; }"""


def quote_card(cid, lines, src):
    """Spoken words on record (reused by `clarin`): lines appear one by one; src = who said it / where it was printed."""
    ps = "".join(f'<p id="{cid}-l{i}">{t}</p>' for i, t in enumerate(lines))
    return f'{ps}<span id="{cid}-src" class="src">{src}</span>'


def quote(sid, dur, q):
    vis = f'{{ path: [[0, 0.95, -3.05]], y: {LY}, face: -1.25 }}'
    cam = cam_shots([
        (0, [1.0, 1.2, 2.5], [0.4, 2.6, -3.4], 34, [0.9, 1.3, 1.6], [0.4, 2.65, -3.4]),
        (q[1], [1.6, 1.3, 0.5], [0.9, 2.7, -3.0], 30, [1.4, 1.55, -0.5], [0.9, 2.75, -3.0]),
        (q[5], [-0.5, 1.2, 1.1], [0.6, 2.6, -3.3], 30, [-0.35, 1.6, 0.3], [0.6, 2.65, -3.3]),
        (q[6], [0.35, 0.9, 3.4], [0.2, 2.25, -3.4], 30, [0.3, 1.3, 2.2], [0.2, 2.35, -3.4]),
    ], dur)
    opts = (f'{{ camera: {cam}, show: {{ fallen: true, neighbors: true, visitor: true }}, visitor: {vis}, '
            f'cues: {{ doorsOpen: -10, glow: -10 }} }}')
    card = quote_card("qu", ["“정말 믿을 수가 없네요.”", "“친구들을 보러 올 때마다,", "다들 죽어 있거나, 무슨 일이 생겨요.”"],
                      '이웃들의 증언 · <b>Clarín 1979년 5월 29일</b> 보도')
    overlay = f"""    {clip('qu-dim', q[1] - 0.2, q[5] - q[1], 'dim')}
    {clip('qu-card', q[1], q[5] - q[1] - 0.2, 'qcard', card)}"""
    css = QUOTE_CSS + """
    .dim { position: absolute; inset: 0; background: rgba(10,11,12,.55); opacity: 0; }"""
    tweens = f"""    tl.fromTo("#qu-dim", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, {q[1] - 0.2});
    tl.to("#qu-dim", {{ opacity: 0, duration: 0.4 }}, {q[5] - 0.6});
    tl.fromTo("#qu-card", {{ opacity: 0, y: 24, clipPath: "inset(0% 0% 66% 0%)" }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, {q[1]});
    tl.fromTo("#qu-l0", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {q[1] + 0.1});
    tl.to("#qu-card", {{ clipPath: "inset(0% 0% 45% 0%)", duration: 0.4, ease: "power2.out" }}, {q[2] - 0.1});
    tl.fromTo("#qu-l1", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {q[2]});
    tl.to("#qu-card", {{ clipPath: "inset(0% 0% 24% 0%)", duration: 0.4, ease: "power2.out" }}, {q[3] - 0.1});
    tl.fromTo("#qu-l2", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {q[3]});
    tl.to("#qu-card", {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.4, ease: "power2.out" }}, {q[4] + 0.1});
    tl.fromTo("#qu-src", {{ opacity: 0, x: -16 }}, {{ opacity: 1, x: 0, duration: 0.45, ease: "power3.out" }}, {q[4] + 0.2});
    tl.to("#qu-card", {{ opacity: 0, duration: 0.3 }}, {q[5] - 0.5});"""
    return scene3d(sid, dur, "monserrat", "createMonserrat", opts, overlay, tweens, css)


# ---------------------------------------------------------------- 2 이상한 점: 진단서 (2D 도식)

CERT_BLDG = ('<svg width="120" height="120" viewBox="0 0 120 120"><rect x="20" y="14" width="80" height="100" fill="none" stroke="#E9E5DD" stroke-width="4"/>'
             + "".join(f'<rect x="{x}" y="{y}" width="14" height="14" fill="#E9E5DD" opacity=".55"/>' for y in (28, 52, 76) for x in (36, 70))
             + '<rect x="52" y="92" width="16" height="22" fill="#E9E5DD"/></svg>')
CERT_HOSP = ('<svg width="120" height="120" viewBox="0 0 120 120"><rect x="14" y="30" width="92" height="84" fill="none" stroke="#E9E5DD" stroke-width="4"/>'
             '<rect x="52" y="44" width="16" height="44" fill="#E9E5DD"/><rect x="38" y="58" width="44" height="16" fill="#E9E5DD"/></svg>')

CERT_CSS = """
    .cewrap { position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 42%, #1D1F22 0%, #0E0F11 78%); }
    .route { position: absolute; left: 50%; top: 360px; width: 1600px; margin-left: -800px; display: flex; align-items: center; }
    .r-a, .r-b { width: 240px; text-align: center; }
    .r-a b, .r-b b { display: block; font-size: 54px; font-weight: 500; color: #F3F0EA; margin-top: 10px; }
    .route svg { display: block; margin: 0 auto; width: 230px; height: 230px; }
    .claim svg { width: auto; height: auto; }
    .r-line { position: relative; flex: 1; height: 0; border-top: 7px dashed rgba(233,229,221,.6); margin: 0 10px 64px; }
    .amb { position: absolute; left: 0; top: -31px; width: 56px; height: 56px; border-radius: 50%; background: #E9E5DD; }
    .stop { position: absolute; left: 62%; top: -52px; width: 98px; height: 98px; margin-left: -49px; border-radius: 50%; border: 6px solid #F0A23B; }
    .stop span { position: absolute; left: 50%; top: 104px; transform: translateX(-50%); white-space: nowrap; font-size: 52px; color: #F0A23B; font-family: "Black Han Sans"; }
    .claim { position: absolute; left: 62%; top: -300px; margin-left: -100px; width: 200px; text-align: center; }
    .claim svg { display: block; margin: 0 auto 8px; }
    .claim em { font-style: normal; font-size: 40px; color: #F0A23B; }
    .card { position: absolute; left: 160px; top: 140px; width: 980px; background: #D9D5CC; color: #1E2125; padding: 46px 58px 26px; box-shadow: 0 30px 60px rgba(0,0,0,.45); }
    .head { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 4px solid #1E2125; padding-bottom: 16px; margin-bottom: 10px; }
    .head span { font-size: 62px; }
    .head em { font-style: normal; font-size: 28px; padding: 2px 12px 4px; border: 2px solid rgba(30,33,37,.6); }
    .row { display: flex; justify-content: space-between; align-items: center; padding: 22px 0; border-bottom: 2px solid rgba(30,33,37,.25); }
    .row span { font-size: 34px; opacity: .75; }
    .row b { font-weight: 500; font-size: 50px; padding: 0 14px 4px; }
    .row i { display: block; width: 300px; height: 62px; border: 5px dashed #C4801F; }
    .note { position: absolute; left: 1200px; top: 330px; width: 640px; padding: 34px 40px 30px; background: rgba(20,22,25,.92); border-left: 8px solid #F0A23B; }
    .note small { display: block; font-size: 28px; color: #E9E5DD; opacity: .85; }
    .note p { font-size: 60px; white-space: nowrap; line-height: 1.15; color: #F3F0EA; margin-top: 16px; }
    .note em { display: block; font-style: normal; font-size: 30px; color: #E9E5DD; margin-top: 16px; }"""


def certificate(sid, dur, q):
    rows = [("ce-r1", "사망일", "1979년 3월 24일"), ("ce-r2", "고인", "육촌 · 60대"), ("ce-r3", "사인", "심장마비")]
    rh = "".join(f'<div id="{i}" class="row"><span>{a}</span><b>{b}</b></div>' for i, a, b in rows)
    rh += '<div id="ce-r4" class="row"><span>부검</span><i></i></div>'
    route = (f'<div class="r-a">{CERT_BLDG}<b>아파트</b></div><div class="r-line"><div id="ce-amb" class="amb"></div>'
             f'<div id="ce-stop" class="stop"><span>가는 길에</span></div>'
             f'<div id="ce-claim" class="claim">{person_card(118, 150, AMBER, 4, dashed=True)}<em>본인 말</em></div></div>'
             f'<div class="r-b">{CERT_HOSP}<b>병원</b></div>')
    inner = (f'<div id="ce-route" class="route">{route}</div>'
             f'<div id="ce-card" class="card"><div class="head"><span class="disp">사망진단서</span><em>재현</em></div>{rh}</div>'
             '<div id="ce-note" class="note"><small>한 기록에만 있는 장면</small><p class="disp">“부검이 필요한가요?”</p>'
             '<em>구급차 안, 그 여자가 의사에게</em></div>')
    markup = f"""    {clip('ce-wrap', 0, dur, 'cewrap', inner)}
    {clip('ce-re', 0.3, dur - 0.3, 'tag-re', '재현')}"""
    script = f"""    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#ce-wrap", {{ scale: 1 }}, {{ scale: 1.05, duration: {dur}, ease: "none" }}, 0);  // slow push, like the 3D shots
    tl.fromTo("#ce-route", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, 0.1);
    tl.fromTo("#ce-amb", {{ x: 0 }}, {{ x: 660, duration: {round(q[1] - 0.6, 2)}, ease: "power1.inOut" }}, 0.5);  // 60% of the 1100 px line
    tl.fromTo("#ce-stop", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.4, ease: "power3.out" }}, {q[1] + 0.3});
    tl.fromTo("#ce-claim", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, {q[2] + 0.2});
    tl.to("#ce-route", {{ opacity: 0, y: -30, duration: 0.45, ease: "power2.in" }}, {q[3] - 0.5});
    tl.fromTo("#ce-card", {{ opacity: 0, y: 60, rotation: -2 }}, {{ opacity: 1, y: 0, rotation: -1, duration: 0.7, ease: "power3.out" }}, {q[3] - 0.1});
    tl.fromTo("#ce-r1", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "power3.out" }}, {q[3] + 0.3});
    tl.fromTo("#ce-r2", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "power3.out" }}, {q[3] + 0.6});
    tl.fromTo("#ce-r3", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "power3.out" }}, {q[3] + 0.9});
    tl.fromTo("#ce-r3 b", {{ backgroundColor: "rgba(240,162,59,0)" }}, {{ backgroundColor: "rgba(240,162,59,1)", duration: 0.35 }}, {q[4] + 0.2});
    tl.fromTo("#ce-r4", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {q[4] + 0.6});
    tl.fromTo("#ce-note", {{ opacity: 0, x: 40 }}, {{ opacity: 1, x: 0, duration: 0.5, ease: "power3.out" }}, {q[5] + 0.2});
    tl.fromTo("#ce-note p", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {q[6] + 0.3});
    tl.fromTo("#ce-r4 i", {{ borderColor: "rgba(196,128,31,1)" }}, {{ borderColor: "rgba(240,162,59,1)", scale: 1.06, duration: 0.4, ease: "power2.out" }}, {q[6] + 0.9});
    window.__timelines["{sid}"] = tl;"""
    return wrap(sid, dur, CERT_CSS, markup, script)


def __getattr__(name):  # any scene id without its own function yet
    return placeholder


def ambience(DATA):
    """Room tone (synthesized, assets/sfx/room-tone.mp3, 60 s) under the stairwell scenes, quieter under the board.
    Each bed must fit in the 60 s file."""
    sc = {s["id"]: s for s in DATA["scenes"]}
    beds = []
    if "stairs" in sc and "quote" in sc:
        st, en = sc["stairs"]["start"], sc["quote"]["end"]
        beds.append(("room-tone", st, min(60.0, en - st), 0.7, 1.5, 0.6))
    if "certificate" in sc:
        c = sc["certificate"]
        beds.append(("room-tone", c["start"], min(60.0, c["end"] - c["start"]), 0.35, 0.4, 1.2))
    return beds


def sfx_events(DATA):
    """(bundled sfx name, absolute hit time s, volume). One whoosh per scene cut by default."""
    return [("whoosh-short" if i % 2 else "whoosh", s["start"] + 0.05, 0.35) for i, s in enumerate(DATA["scenes"][1:])]
