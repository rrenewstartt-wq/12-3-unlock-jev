# Codex / ChatGPT operational instructions — mystery-unlock-style

This is the cloud-first entrypoint for the existing, **unchanged** mystery-unlock-style visual and narrative system. Read `CLAUDE.md` plus `docs/script-formula.md`, `docs/visual-style.md`, and `docs/originality.md` before making an episode. For HyperFrames composition changes, also read `episodes/<ep>/AGENTS.md` and the installed HyperFrames skill/docs.

## Division of responsibilities
- ChatGPT / Work: case discovery, primary-source research, Korean scripts, editorial review, and human checkpoints.
- Codex: edit episode source files, implement 3D scenes, validate and fix rendering/code.
- GitHub Actions: **cloud-only** build, automated quality checks, MP4 render, thumbnail creation, artifact upload.
- Local PC: optional final viewing/human fact-rights confirmation and exceptional repairs, not a required rendering dependency.

## Authoritative files and workflow
- Do not edit generated `index.html`, `compositions/*.html` manually. Edit `data/script.txt` and `scenes.py`, then run `data/build_script.py` and `build.py`.
- Preserve the original 7-stage story, #1E2125 ground / #F0A23B amber highlight, 1920×1080 framing, '재현' labels, and 7 diagram principles.
- Every caption and onscreen factual claim needs a traceable primary-source entry in `data/facts.md`. Do not convert Wikipedia references into verified primary evidence.
- Avoid names of unconfirmed persons, invented scene details, unverified motives/causes of death, or copied competitor visuals.
- A missing scene function silently becomes a placeholder in the existing template; **the cloud preflight must reject such episodes**.
- Never force check success by lowering lint/check thresholds. Do not publish or upload to YouTube without explicit human approval.
- Never commit render output, screenshots of source benchmark videos, `node_modules`, secrets or tokens.

## Useful commands
From the repository root:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/cloud_runner.py preflight --episode ep01-somerton
python3 scripts/cloud_runner.py check --episode ep01-somerton
python3 scripts/cloud_runner.py check --episode ep02-yiya-murano --allow-incomplete   # episode in production (what PRs run)
python3 scripts/changed_episodes.py --base origin/main                                 # which episodes a PR checks
python3 scripts/cloud_runner.py render --episode ep01-somerton --thumb-large "73년" --thumb-small "이름 없던 남자"
```

The full cloud release path lives in `.github/workflows/mystery-cloud.yml`, with details in `docs/cloud-first.md`. GitHub Actions artifacts contain final.mp4 and two JPG thumbnails; release/publication approval remains a separate human step.
