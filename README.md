# mystery-unlock-style

해외 실화 미제사건 롱폼(16:9) 채널 하네스. 벤치마크 [@unlock_kr](https://www.youtube.com/@unlock_kr) 의
**형식**(제목 공식, 대본 7단계, 3D 재연 + 인포그래픽 + 하단 자막, 단색·그레인 썸네일)을 분석해 가져오고,
대본·그림·대표색(앰버)은 직접 만든다. 실행: 저장소 루트에서 `claude`

**독립 저장소다.** 예전에는 `claude-harness` 저장소의 `mystery-unlock-style/` 폴더였고, 같은 채널을 노린 작업이
여러 하네스·브랜치에 흩어져 있었다. 2026-12-05 에 이곳 하나로 모았다 — 무엇을 가져오고 무엇을 두고 왔는지는 `docs/CONSOLIDATION.md`.

**다른 PC·계정에서 그대로 재현:** `bash scripts/setup.sh` (설치 → 자산 복원 → 결과 비교, `docs/SETUP.md`).
**이어서 작업:** `STATUS.md` (정해진 것, 결정 대기, 다음 순서).

## 구성
```
CLAUDE.md                운영 지침 (파이프라인, 지킬 것)
AGENTS.md                Codex/ChatGPT 용 지침(클라우드 렌더 흐름)
.claude/skills/          /benchmark  /scout  /plan  /make-episode  /review  /thumbnail
.claude/agents/          기획·소재 발굴 팀: case-scout, source-verifier, risk-reviewer, episode-planner
                         대본 팀: script-writer, script-critic
                         썸네일 팀: thumb-copywriter, thumb-copy-critic(문구) / thumb-director, thumb-builder, thumb-critic(이미지)
.agents/skills/typesafe-ai/  TypeSafe Jev(타입 질문 → 보정된 확률) 연동 지침 — 키워드 판정을 질문으로 바꿀 때
.github/workflows/mystery-cloud.yml  PR 때 테스트 + 바뀐 에피소드만 빌드·HyperFrames check, 수동 실행 시 클라우드 MP4 + 썸네일
docs/
  benchmark-report.md    @unlock_kr 분석 (제목·대본 시간표·화면·썸네일, 6편 2026-12-04)
  script-formula.md      대본 7단계, 두 시점 구조 시간표, 문장 규칙, 제목 공식
  script-voice.md        대본 목소리 기준서(대본 팀)
  visual-style.md        룩, 3D 재연 도구, 도식 원칙 7개, 썸네일, 소리
  thumbnail-formula.md   썸네일 팀 기준서: 벤치마크 원리 6개, spot/flood, 검수 기준
  thumbnail-benchmark.md 장르 히트작 썸네일 76장 분석(채널 13곳) — 썸네일 규칙의 근거, formula 보다 우선
  originality.md         가져오는 것(형식) / 가져오지 않는 것(표현)
  voice.md               내 목소리 복제 내레이션(VoxCPM2) 흐름
  topic-criteria.md      소재 기준·점수·제외 기준·후보 형식
  cloud-first.md         GitHub Actions 클라우드 렌더(사람 검수 전에는 공개 승인 아님)
  CONSOLIDATION.md       흩어진 하네스·브랜치를 이 저장소로 모은 기록
  reference/             다른 하네스에서 가져온 @unlock_kr 분석(참고용, 근거 수준 표시)
scripts/
  benchmark.py           공개 메타데이터·자막 수집(yt-dlp 또는 --source supadata) → summary.json + 대본 시간표 (원본은 raw/, 커밋 안 함)
  structure_check.py     에피소드 대본의 질문·막힘·전환·되감기·회수 위치를 벤치마크 시간표와 비교
  new_episode.py         ep01 엔진을 복사해 새 에피소드 뼈대 생성 (바로 build·check 통과)
  thumbnail.sh           썸네일 컨셉 페이지(c*.html) 촬영 → 보정 → 검수표
  thumb_grade.py         spot(어둠 속 앰버) / flood(앰버 속 다른 색) 보정, 그레인, 글자판
  thumb_photo.py         공개 기록 사진을 크게 배치(앰버/흑백 톤, 가장자리 페이드, 그레인) → thumb_text.py 로 글자
  thumb_text.py          장르식 두 줄 큰 글자판(흰 줄 + 앰버 줄, 외곽선) + 동그라미·화살표
  thumb_review.py        크기별(360/246/168px) 미리보기 + 대비·크기·벤치마크 거리 숫자
  thumb_assets.py        Poly Haven CC0 모델·질감·HDRI 찾기/받기 + restore/lock/verify (thumbkit/assets.lock.json sha256)
  setup.sh               새 환경 한 번에: 도구 확인·패키지·Chromium·자산 복원·재현 확인
  verify_repro.py        커밋된 결과와 같은지 확인(사진·글자 썸네일 바이트 비교, --3d 3D 재촬영)
  fetch_benchmark.py     커밋하지 않는 벤치마크 썸네일 다시 받기
  voice.py               내레이션 pack(대본 → 줄 단위) / import(WAV → 자막·장면 재계산)
  topics.py              소재 백로그: add(중복·이미 다룬 사건 거름) / list / check / set / show / rescore
  cloud_runner.py        preflight(자리표시 장면 거부) → check(--allow-incomplete: 제작 중은 경고) → render + 썸네일 2장 → cloud-report.json
  changed_episodes.py    PR 이 바꾼 에피소드 고르기(공용 코드면 ep01 도, 문서만이면 없음) — Actions 검사용
tests/                   python3 -m unittest discover -s tests
notebooks/voxcpm2_voice.ipynb  Colab: 내 목소리 등록 → 에피소드 줄 생성 → zip
thumbkit/                썸네일 3D 정지 장면 도구(thumbkit.js: CC0 모델·질감·HDRI, 종이, 조명, 초점 마스크) + three.js
config/voice.json        목소리 설정(consent: own, ultimate_clone, 레퍼런스 문장)
config/topics.json       소재 점수 가중치·제외 기준
data/topics/             backlog.json(후보), covered.json(이미 다룬 사건), plans/(기획안)
data/benchmark/          벤치마크 요약
episodes/
  ep01-somerton/         시험편 「73년 만에 이름을 찾은 해변의 남자」 (v3, 3:03)
  ep02-yiya-murano/      「무죄 3년 만에 종신형으로 뒤집힌 아르헨티나 독살 사건」 대본 v2(46장면, 읽기 속도 약 16:30) — 장면은 아직 자리표시
```

## ep01-somerton
1948년 호주 서머턴 해변의 신원 미상 남성, 2022년 DNA 계보 분석으로 이름이 밝혀진 사건.
장면 10개(3D 재연 4: 새벽 해변·전날 저녁·기차역 보관소·엔딩 / 도식 6: 유류품·73년 장부·검안 소견·시계 주머니·책 뒤표지 암호·DNA 계보),
하단 자막 + 효과음. 내레이션은 본인 목소리 복제로 나중에 넣는다(음성 자리는 준비됨), 음악도 나중. 사실 근거는 `episodes/ep01-somerton/data/facts.md`.

다시 만들기:
```bash
cd episodes/ep01-somerton
python3 data/build_script.py && python3 build.py
npx hyperframes check
npx hyperframes render -o renders/ep01.mp4
```

필요한 것: Python 3(Pillow, numpy), Node + `npx hyperframes`(package.json 에 버전 고정), ffmpeg, yt-dlp(벤치마크), Playwright Chromium(썸네일).
