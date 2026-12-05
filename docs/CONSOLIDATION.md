# 독립 저장소로 통합한 기록 (2026-12-05)

@unlock_kr 형식의 해외 실화 미제사건 롱폼 채널 작업이 `claude-harness` 저장소 안의 여러 하네스·브랜치에 흩어져 있었다.
같은 벤치마크를 세 곳에서 따로 분석했고, ep02 대본은 병합되지 않은 브랜치에 남아 12/4 작업이 그 존재를 모른 채 진행됐다.
이 저장소를 **유일한 작업 장소**로 정하고 아래처럼 모았다.

## 가져온 것

| 출처 (claude-harness) | 무엇 | 이 저장소의 위치 | 방법 |
|---|---|---|---|
| `mystery-unlock-style/` (main, PR #14 #16) | 하네스 전체: 지침·스킬·에이전트·스크립트·문서·ep01 | 저장소 루트 | `git subtree split` — 커밋 이력 21개 보존 |
| `claude/friendly-babbage-bpzvhg` (12-04, PR 없음) | @unlock_kr 6편 재분석, 두 시점 구조 시간표, `structure_check.py` | 같음 | 위와 함께 |
| `claude/vibrant-davinci-52z0si` (11-20, PR 없음) ⊃ `claude/friendly-cori-gpzjq9` | ep02 이야 무라노: 소재 발굴·검증, 기획안, 원문 확인, 대본 v1·v2, 대본팀 에이전트 | `episodes/ep02-yiya-murano/`, `data/topics/`, `.claude/agents/script-*` | 병합(STATUS.md 만 충돌 → 손으로 합침), v2 대본으로 다시 빌드 |
| `codex/mystery-cloud-first-20261118` (PR #15, 열림) | 클라우드 렌더: `cloud_runner.py`, 테스트, Actions 워크플로, `AGENTS.md`, `docs/cloud-first.md`, new_episode 의 package 이름 수정 | 같은 이름 | 경로를 루트 기준으로 고침. `requirements-cloud.txt`(numpy·Pillow 구버전)는 버리고 재현용 `requirements.txt` 를 씀. Playwright 1.63.0 으로 맞춤. 워크플로는 PR·수동 실행만 |
| `codex/mize-sagun-harness` (PR #9, 열림) | @unlock_kr 두 편 시간코드 비트·화면·소리 관찰, 초기 썸네일 4장 관찰 | `docs/reference/` | 원문 그대로 + 머리말(근거 수준: vidIQ 도구 보고) |

## 가져오지 않은 것 (이유)

| 출처 | 이유 |
|---|---|
| mize-sagun 의 나머지(Remotion 렌더러, 단계 검사 `harness.py`, 훅 랩, 템플릿) | 같은 채널을 위한 **두 번째 제작 엔진**이다. 이 하네스는 HyperFrames 엔진·ep01·ep02 가 이미 돌아간다. 둘을 같이 두면 중복이 그대로 남는다. 훅 랩(첫 3초 5안 → 블라인드 평가)은 필요해지면 `/review` 에 단계로 넣는다. |
| true-crime-es (PR #10~13, `true-crime-es` 독립 저장소) | 스페인어 채널 — 다른 제품이다. 이미 자기 저장소가 있다. @unlock_kr 형식 각색(`unlock_adaptation`)은 그쪽 몫. |
| mystery-narration (`claude/determined-ramanujan-ugz4bl`), knowledge-narration (PR #17) | 벤치마크·형식이 다른 채널(괴담·지식 내레이션). |
| claude-harness 의 다른 하네스(funny-shorts, public-science-short, youtube-analysis 등) | 관계없음. |

## claude-harness 에서 정리할 것 (사람이 결정)

이 저장소로 옮겼으니 더 고치지 않는 것들이다. 닫거나 보관하는 것은 사용자가 정한다.

- `mystery-unlock-style/` 폴더 — README 에 "이동함: 12-3-unlock-jev" 한 줄을 남기거나 폴더를 지운다.
- 브랜치 `claude/friendly-babbage-bpzvhg`, `claude/vibrant-davinci-52z0si`, `claude/friendly-cori-gpzjq9` — 내용이 모두 여기 있다.
- PR #15 (codex/mystery-cloud-first) — 내용이 여기 있다.
- PR #9 (codex/mize-sagun) — 분석 문서는 여기 있다. mize-sagun 엔진을 계속 쓸 계획이 없다면 닫는다.

## 이후 규칙

`CLAUDE.md` 의 "저장소 하나, 작업 흐름 하나" — 세션 시작 때 열린 PR과 최근 브랜치를 보고, 끝날 때 PR을 열고 `STATUS.md` 를 갱신한다.
