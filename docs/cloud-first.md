# Cloud-first operation (ChatGPT / Codex / GitHub Actions)

Goal: generate the final 1920×1080 MP4 and two amber thumbnails in the **cloud**, leaving the local PC for optional final viewing and exceptions. This adds an execution layer to the existing mystery-unlock-style code; it does **not** replace the HyperFrames / Three.js / GSAP engine.

## Responsibilities

| Step | Main service | Output |
|---|---|---|
| Research and approval | ChatGPT / Work, human | facts ledger, script |
| Scene authoring and code changes | Codex + GitHub | episode source / PR |
| Offline preflight + source tests | GitHub Actions | console results |
| HyperFrames browser check | GitHub Actions | cloud-report.json |
| Full MP4 render (manual trigger) | GitHub Actions | renders/final.mp4 |
| Custom 3D still or video-frame fallback | GitHub Actions | thumbnail/thumb-notext.jpg, thumb-text.jpg |
| Final human fact/right/visual review | Browser/PC | approval decision; no automatic publishing |

## One-time setup

1. Work in a feature branch; keep main untouched until review.
2. Enable GitHub Actions in repository settings, ensure Actions minutes/artifact storage are available. This is a **private** repository, so usage/billing limits apply.
3. After .github/workflows/mystery-cloud.yml is on **main**, choose Actions → Mystery / cloud-first video build → Run workflow. GitHub workflow_dispatch is only available once the workflow exists on the default branch.
4. Node.js 22, Python 3.12, FFmpeg, NumPy, Pillow, Playwright/Chromium are installed by the runner. HyperFrames CLI stays pinned to 0.9.59, matching the existing episode package.json.
5. Keep the GitHub Actions workflow permissions at contents:read. No secret or YouTube token is required to render. No upload to YouTube is performed.

## Run a cloud job

Actions → Mystery / cloud-first video build → Run workflow:
- episode: ep01-somerton (or a committed and fully implemented epNN-slug)
- render_full: true
- quality: standard (upgrade to high after performance measurement)
- thumb_large / thumb_small: optional. For ep01 they default to "73년" and "이름 없던 남자".
- Output: open the completed run → Artifacts → mystery-<episode>-<run id>; download final.mp4, two JPEGs, and cloud-report.json.

Artifact retention is configured for **14 days**. Download and back up approved originals to a durable destination (for example your private Google Drive). A future optional Drive transfer should use scoped credentials stored as GitHub Actions secrets, not tokens pasted in a PR/chat. An artifact is cloud storage, but it is not permanent storage.

### On the PR branch

Every pull request runs the unit tests and then checks **only the episodes the PR changed** (`scripts/changed_episodes.py`),
one job per episode, **without paying the cost of a complete render**:

| What the PR changes | Episodes checked |
|---|---|
| files in `episodes/<ep>/` | that episode |
| shared code (`scripts/`, `thumbkit/`, `assets/`, `requirements.txt`, the workflow, tests …) | also `ep01-somerton` as the reference |
| only docs / research data (`docs/`, `*.md`, `data/topics/`, `data/benchmark/`, `.claude/`, `notebooks/`) | none (unit tests only) |

On a PR an episode still in production (placeholder scenes, the scaffold script, an unfilled facts ledger) is built and
checked with `--allow-incomplete`: it passes, the job summary lists what is missing, and the report says
`render_ready: false` / `check-passed-incomplete`. Build errors, HyperFrames check errors and structural errors still fail.
A manual run checks strictly, so the render job only starts for a render-ready episode. Full rendering is intentionally opt-in via workflow_dispatch after merging; no claim of successful MP4 generation should be made until that action has completed and the artifact has been inspected.

## Quality gates

1. data/script.txt contains no scaffold placeholders and each @scene has a real Python scene function.
2. data/facts.md is present; uncertain facts are reported as warnings, *not converted into approval*. The ep01 ledger currently cites Wikipedia and has unverified rows. Verify primary records before publication.
3. HyperFrames check must pass; do not bypass errors or weaken the visual rules.
4. ffprobe must confirm a nonempty 1920×1080 MP4 and approximately the expected script duration.
5. Generate both thumbnails (custom 3D via thumbnail/thumb.html where present; otherwise derive from a movie frame with the existing amber Pillow thumbnail treatment). A custom-scene error is explicitly reported before fallback.
6. cloud-report.json always says human_review_required=true and publication_approved=false. The existence of final.mp4 is **not** clearance to publish.
7. MP4, generated HTML, thumbnails, private benchmark originals, secrets and dependencies are not committed.

## Running the same job locally (optional diagnostic only)

From the repository root with prerequisites installed:

    python3 -m unittest discover -s tests -v
    python3 scripts/cloud_runner.py preflight --episode ep01-somerton
    python3 scripts/cloud_runner.py check --episode ep01-somerton
    python3 scripts/cloud_runner.py render --episode ep01-somerton --quality standard

The local PC should not be needed in normal operation.

## Future enhancements

- Attach durable Google Drive backup once a narrow-scope credential or user-approved upload mechanism is configured.
- Optional dedicated cloud VM or self-hosted runner if GitHub-hosted 2-vCPU render is too slow or reaches job limits.
- Add explicit human approval and YouTube scheduled-upload gates only as a separate, permissioned workflow.
