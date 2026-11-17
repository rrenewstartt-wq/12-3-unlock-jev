# mystery-unlock-style

해외 실화 미제사건 롱폼(16:9) 채널 하네스. 벤치마크 [@unlock_kr](https://www.youtube.com/@unlock_kr) 의
**형식**(제목 공식, 대본 7단계, 3D 재연 + 인포그래픽 + 하단 자막, 단색·그레인 썸네일)을 분석해 가져오고,
대본·그림·대표색(앰버)은 직접 만든다. 실행: `cd mystery-unlock-style && claude`

## 구성
```
CLAUDE.md                운영 지침 (파이프라인, 지킬 것)
.claude/skills/          /benchmark  /make-episode  /review
docs/
  benchmark-report.md    @unlock_kr 분석 (제목·대본·화면·썸네일)
  script-formula.md      대본 7단계, 문장 규칙, 제목 공식
  visual-style.md        룩, 3D 재연 도구, 도식 원칙 7개, 썸네일, 소리
  originality.md         가져오는 것(형식) / 가져오지 않는 것(표현)
scripts/
  benchmark.py           yt-dlp 로 공개 메타데이터·자막 수집 → summary.json (원본은 raw/, 커밋 안 함)
  new_episode.py         ep01 엔진을 복사해 새 에피소드 뼈대 생성 (바로 build·check 통과)
  thumbnail.sh           3D 정지 프레임 → 앰버 듀오톤 썸네일 2종
data/benchmark/          벤치마크 요약
episodes/
  ep01-somerton/         시험편 「73년 만에 이름을 찾은 해변의 남자」 (2:54)
```

## ep01-somerton
1948년 호주 서머턴 해변의 신원 미상 남성, 2022년 DNA 계보 분석으로 이름이 밝혀진 사건.
장면 10개(3D 재연 4: 새벽 해변·전날 저녁·기차역 보관소·엔딩 / 도식 6: 유류품·73년 장부·검안 소견·시계 주머니·책 뒤표지 암호·DNA 계보),
하단 자막 + 효과음(내레이션·음악 없음). 사실 근거는 `episodes/ep01-somerton/data/facts.md`.

다시 만들기:
```bash
cd episodes/ep01-somerton
python3 data/build_script.py && python3 build.py
npx hyperframes check
npx hyperframes render -o renders/ep01.mp4
```

필요한 것: Python 3(Pillow, numpy), Node + `npx hyperframes`(package.json 에 버전 고정), ffmpeg, yt-dlp(벤치마크), Playwright Chromium(썸네일).
