# 현재 상태와 다음 할 일 (2026-12-05 기준)

새 세션·다른 계정에서 이어 갈 때 이 파일부터 읽는다. 설치는 `docs/SETUP.md` (`bash scripts/setup.sh`).

## 2026-12-05 독립 저장소로 통합
- `claude-harness/mystery-unlock-style` → 이 저장소(이력 포함). 12/4 벤치마크 갱신과 **잊혀 있던 ep02 브랜치**를 합쳤다.
  Codex 클라우드 렌더(`scripts/cloud_runner.py`, `.github/workflows/mystery-cloud.yml`, `AGENTS.md`)와 mize-sagun 의 @unlock_kr 분석(`docs/reference/`)도 가져옴.
  자세한 출처와 정리 대상 브랜치·PR: `docs/CONSOLIDATION.md`.
- PR 검사(Actions): 바뀐 에피소드만 빌드·check, 제작 중 에피소드는 경고로 통과(`docs/cloud-first.md`). 렌더는 수동 실행 + 엄격 검사.
- 확인: `setup.sh` 재현 "모두 같음", 단위 테스트 통과(지금 16개), ep01 preflight·HyperFrames check 통과, ep02 build 통과(preflight 는 장면 46개가 자리표시라 거부 — 정상).

## 2026-12-04 벤치마크 갱신 (6편)
- @unlock_kr 영상 6편(+2: 11-20 「14년만에 풀린 일본 장기 미제사건」 45만, 11-27 「…고토 멘션 사건」 8.8만), 구독자 3.83만.
  수집은 Supadata(`benchmark.py --source supadata`) — yt-dlp 경로는 봇 확인에 막힌다.
- **대본:** 최신 두 편이 같은 "해결 사건 두 시점 구조"(첫 질문 8~12% → 막힘 46% → 전환 47% → 가해자 쪽 되감기 59% → 판결·회수).
  `docs/script-formula.md` 에 넣었고, `scripts/structure_check.py` 로 에피소드 대본을 그 시간표와 비교한다.
- **썸네일:** 최근 두 편은 빨간 바탕을 버리고 흰·회색 바탕 + 빨간 점 하나(spot). 하네스의 spot 모드와 같은 방향.
- **길이·제목:** 11분 안팎 편이 16~19분 편보다 성과가 좋다. 사건명을 제목에 넣은 편이 가장 느리다 → 롱폼 첫 목표 11분, 제목에 사건명 넣지 않기.
- ep01(3분, 갱신 전 구조)은 structure_check 3/8 — 시험편이라 그대로 두고, ep02 부터 두 시점 구조로 쓴다.

## 지금까지 정해진 것
| 항목 | 결정 | 근거 문서 |
|---|---|---|
| 채널 | 해외 실화 미제사건 롱폼 16:9, 벤치마크 @unlock_kr 의 형식만(표현은 직접) | `docs/originality.md` |
| 대표색 | 앰버 하나(빨간 단색은 벤치마크의 것) | `docs/visual-style.md` |
| 화면 | 도식은 2D(검은 보드), 재연은 3D "섞기" 방식(사실적 CC0 세계 + 무채색 + 초점 하나만 앰버) — 정지 화면 시험까지, 본편 적용은 아직 | `docs/visual-style.md` |
| 내레이션 | 본인 목소리 복제(VoxCPM2, Colab) — 나중에. 음악도 나중 | `docs/voice.md` |
| 썸네일 | **장르 히트작 분석으로 개정:** 공개 기록 사진(실제 얼굴 허용, 조건부) 또는 사진 같은 이미지를 크게 + 두 줄 큰 글자(위 흰 줄 + 아래 앰버 명사구). CC0 3D 썸네일은 약해서 보조 | `docs/thumbnail-benchmark.md`, `docs/thumbnail-copy.md` |
| 제목 | 숫자+결과 / 모순+이유 / 뜻밖의 결말 / 최상급. 비교·경고형 안 씀 | `docs/script-formula.md` |
| 팀 | 기획·소재(case-scout, source-verifier, risk-reviewer, episode-planner), 썸네일 문구(thumb-copywriter, thumb-copy-critic), 썸네일 이미지(thumb-director, thumb-builder, thumb-critic) | `.claude/agents/` |

## ep01 서머턴 맨 (기준 잡기용 시험편, 3분)
- 영상: `episodes/ep01-somerton` — 빌드됨(렌더는 `npm run render`, 약 35분). 내레이션·음악 없음, 효과음만.
- 썸네일 최신: 1948 경찰 사진(퍼블릭 도메인) + 문구 검수 상위 3안 `thumbnail/out/copy-1~3.jpg`
  1. "상표가 전부 잘린 옷 속엔 / ‘끝났다’ 쪽지 한 장" (본안) · 2. "모자도 지갑도 신분증도 없이 / 옷 상표까지 잘린 남자" · 3. "병리학자 “자연사일 리 없다” / 독극물도 안 나온 시신"
  — 근거·채점은 `thumbnail/copy.md`, `thumbnail/copy-review.md`.
- 남은 지적: 제목 「73년 만에 이름을 찾은 해변의 남자」는 신원이 경찰 공식 확인 전이라 단정처럼 읽힐 수 있다(대안 T3 「여행가방에 이름까지 남아 있었는데 73년 동안 신원을 몰랐던 이유」).

## ep02 이야(Yiya) 무라노 (1979 부에노스아이레스, 진행 중)
- 소재: 스페인어권 2차 발굴 → 선정(`data/topics/backlog.json`), 기획안 `data/topics/plans/yiya-murano-monserrat-1979.md`
  (0절 = 원문 확인 정정표, 본문보다 우선), 원문 확인 `-sources.md`, 당시 지면 자료 후보 `-archive.md`.
- `episodes/ep02-yiya-murano`: **대본 v2 초안**(11-20, 대본팀 script-writer, 46장면, 읽기 속도 기준 16:30). 구성 `-beats.md`, 재료 `-factpack.md`.
  - **샘플(2026-12-05):** 앞 4장면(stairs·visitor·quote·certificate, 0:00–1:14) 실제 장면으로 구현 → `renders/ep02-sample-1min.mp4`(커밋 안 함, `render --end 73.6` 으로 다시 만듦).
    3D 세트 `assets/lib/monserrat.js`(입구·계단·층계참·이웃 문, 쓰러진 사람은 실루엣만), 인용 카드 `quote_card`(→ `clarin` 에서 다시 씀), 진단서 카드(재현).
    이 4장면 자막의 근거는 `data/facts.md` 의 "(v2)" 행으로 보강함. 내레이션·음악 없음(효과음만).
  - **샘플 v2(같은 날, 사용자 피드백 "전체적인 느낌이 별로"):** 룩을 다시 만듦 → `renders/ep02-sample-1min-v2.mp4`.
    CC0 사진 텍스처(콘크리트·나무) 세트, Quaternius CC0 실사 여성 인물(걷기), 백열전구 주광·림·짙은 그림자, 컷마다 움직이는 카메라 + 핸드헬드,
    합성 룸톤, 진단서 장면 도식 확대·느린 푸시. 방법은 `docs/visual-style.md` "실사 질감". 자산 +4 MB(`assets/tex`, `assets/figures`).
  - 남은 일: script-critic 검토 전 / 5번째 장면부터 `facts.md` v2 대조 / 장면 42개 자리표시.
  - HyperFrames check 경고 1개: `compositions/captions.html` 에 시간 요소 335개(16분 자막이 한 파일) — 장면 묶음별로 나누라는 권고. 렌더 전에 build.py 에서 나눌지 판단.
  - `structure_check` 2/8: v2 는 12/4 "두 시점 구조" 분석 전에 쓰여 첫 질문·막힘·되감기가 없다(전환 0.72). 두 시점 구조로 고칠지, 11분으로 줄일지 결정 필요(아래 결정 대기 6).
  - (아래는 v1 당시 기록)
  장면은 아직 자리표시 — build·check 통과만 확인. 3D 세트(`monserrat.js` 계단·거실·외관, 판사 책상)와 2D 도식 16개가 남음.
- 기획안과 달라진 점: 피해자 셋째 '육촌'은 스페인어 위키 "prima segunda" 로 확인(⚠️ 단일) / 1982 1심은 구두 공판 없는 서면 절차라 3D '법정' 대신 **판사 책상** /
  지도엔 몬세라트·멕시코 거리만 / 길이는 10분 → 약 6분(확인된 사실만으로 채운 결과, 늘리려면 5단계 단서 보강 필요).

## 사용자 결정을 기다리는 것
1. ep01 썸네일 문구 3안 중 선택(또는 A/B 테스트).
2. 사진이 없는 사건의 썸네일 이미지: AI 생성 이미지(HeyGen, 유료 크레딧) 사용 여부.
3. ~~다음 편 사건~~ → 이야 무라노로 진행 중.
4. ~~ep02 제목·길이~~ → 제목 **T3 「무죄 3년 만에 종신형으로 뒤집힌 아르헨티나 독살 사건」**, 길이 **15~20분**(사용자 결정). 대본은 기획팀 구성안(`-beats.md`) → 대본팀(script-writer → script-critic) 으로 다시 씀. 사실 재료는 `-factpack.md`.
5. ep02 기록 자료(archive.md 5절): 무라노 본인 얼굴이 든 1979 잡지 지면을 쓸지, 피해자 이름을 가린 예심 결정문 지면을 쓸지, 미국 URAA 위험 감수 여부.
6. **ep02 길이·구조 재결정:** 11-20 에 15~20분으로 정했지만 12/4 벤치마크는 11분 안팎 편이 더 잘 됐다. v2(16:30)를 유지할지, 두 시점 구조로 11분 안팎으로 다시 짤지.
7. **정리할 브랜치·PR**(claude-harness): `docs/CONSOLIDATION.md` 의 목록을 닫거나 보관할지.

## 다음 순서 (사건이 정해지면)
`/plan <slug>` → facts.md(1차 자료) → 대본 → 장면(3D 섞기 + 2D 도식) → `/review` → 렌더 → `/thumbnail`(문구 먼저) → 음성(본인) → 사람이 업로드.

## 알아 둘 것
- 클라우드 세션은 재시작되면 커밋하지 않은 파일이 사라진다. 결과물은 만들 때마다 커밋한다. 캐시는 `bash scripts/setup.sh` 로 복구된다.
- 유튜브 개별 영상 페이지는 봇 확인이 뜬다(우회하지 않음). 채널 목록·썸네일 이미지는 공개 경로로 받는다(`scripts/fetch_benchmark.py`).
