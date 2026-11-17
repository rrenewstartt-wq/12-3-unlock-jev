"""Shared scene kit for mystery-unlock-style episodes.

Episode scenes.py does `from scenes_kit import *` and defines one function per scene id:
    def <scene_id>(sid, dur, q) -> composition HTML
where q[i] is the scene-local start (s) of caption i. Optionally `sfx_events(data)`.
"""
FONTS = """
    @font-face { font-family: "Gothic A1"; font-weight: 500; src: url("assets/fonts/GothicA1-Medium.ttf"); }
    @font-face { font-family: "Black Han Sans"; font-weight: 400; src: url("assets/fonts/BlackHanSans-Regular.ttf"); }
"""

AMBER = "#F0A23B"
INK = "#E9E5DD"
GROUND = "#1E2125"


def wrap(sid, dur, css, markup, script, module=False):
    stype = ' type="module"' if module else ""
    return f"""<template>
  <style>
{FONTS}
    #root {{ position: absolute; inset: 0; overflow: hidden; background: {GROUND}; color: {INK}; font-family: "Gothic A1", sans-serif; }}
    .disp {{ font-family: "Black Han Sans", sans-serif; font-weight: 400; }}
    .tag-re {{ position: absolute; left: 96px; top: 72px; font-size: 28px; letter-spacing: 0.08em; color: #E9E5DD; background: rgba(20,22,25,0.62);
      border: 2px solid rgba(233,229,221,0.6); padding: 4px 14px 6px; }}
{css}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="1920" data-height="1080">
{markup}
  </div>
  <script{stype}>
{script}
  </script>
</template>
"""


def clip(id_, start, dur, cls="", inner="", style="", extra=""):
    c = f' class="clip {cls}"' if cls else ' class="clip"'
    s = f' style="{style}"' if style else ""
    return f'<div id="{id_}"{c} data-start="{start}" data-duration="{round(dur, 2)}"{s}{extra}>{inner}</div>'


# ---------------------------------------------------------------- 3D scenes

def scene3d(sid, dur, module, factory, opts, overlay="", tweens="", css=""):
    markup = f"""    {clip(sid + '-stage', 0, dur, extra=' data-layout-ignore', style='position:absolute;inset:0')}
    {clip(sid + '-re', 0.3, dur - 0.3, 'tag-re', '재현')}
{overlay}"""
    script = f"""    import {{ {factory} }} from "./assets/lib/{module}.js";
    const render = {factory}(document.getElementById("{sid}-stage"), {opts});
    const st = {{ t: 0 }};
    const tl = gsap.timeline({{ paused: true }});
    tl.to(st, {{ t: {dur}, duration: {dur}, ease: "none", onUpdate: () => render(st.t) }}, 0);
{tweens}
    render(0);
    window.__timelines["{sid}"] = tl;"""
    return wrap(sid, dur, css, markup, script, module=True)
