# 원문 확인 — 이야(Yiya) 무라노 (yiya-murano-monserrat-1979)

- 작성 2026-11-20 · source-verifier · 대상 기획안 `data/topics/plans/yiya-murano-monserrat-1979.md`
- 방법: `curl -A 'Mozilla/5.0'` 로 원문 HTML 을 내려받아 본문만 뽑아 읽음(이전 검증은 WebSearch 요약만). 인용은 원문 그대로, 짧게.
- 판정: ✅ 확인 / ⚠️ 엇갈림·단일 계열 / ❌ 틀림. "1차/2차" 칸: 1차 = 판결문·법원·경찰 기록·당사자 본인 발언, 준1차 = 사건 당시부터 보도한 신문의 회고 기사, 2차 = 그 밖의 언론·위키.

## 0. 판결문을 찾았는가 — **못 찾음**

| 어디 | 어떻게 | 결과 |
|---|---|---|
| SAIJ (www.saij.gob.ar) | 사이트 JS(`busqueda-avanzada.js`)가 만드는 형식 그대로 `/busqueda?r=…&b=avanzada` 호출. `titulo: murano`, `texto: murano`, `texto: murano AND texto: envenenamiento`, `titulo: bolla`, `texto: bolla AND texto: aponte`, `texto: envenenamiento AND fecha-rango:[19850101 TO 19851231]`, 같은 식 1982년, `texto: cianuro AND fecha-rango:[19790101 TO 19901231]`, `texto: veneno AND fecha-rango:[19830101 TO 19871231]`, `texto: homicidio AND texto: calificado AND fecha-rango:[19850501 TO 19850731]` | 이 사건 판결 0건. 'Murano' 판례 8건은 전부 다른 사람(예: "MURANO, Francisco" 1984-10-09 절도 관할 결정 — 사실 확인함, 무관). `texto: homicidio` 같은 넓은 검색은 SAIJ 쪽 502 오류. 1985년 형사·교정 항소법원 판결은 SAIJ 에 수록돼 있지 않은 것으로 보임 |
| SAIJ 학술 문헌 | 'Bolla Aponte' 로 걸린 Schaer, 「Criminales Psicópatas: ni cárcel ni manicomio」(2024, 원출처 microjuris) 본문을 `/view-document?guid=` 로 열람 | 판결 인용 없음. 언론 요약 수준("en 1985, luego de un recurso extraordinario de apelación, fue condenada a prisión perpetua por triple homicidio") — 2차 |
| CSJN (sjconsulta.csjn.gov.ar) | 첫 화면은 열림(200). 검색은 JS 앱이라 curl 로 질의하지 못함 | 확인 못 함. 다만 Clarín 2005 에 따르면 1985-06-28 항소법원 3부가 **연방대법원으로 가는 상고(recurso extraordinario)를 받아들이지 않았다** → CSJN 판례집에 본안 판단이 실렸을 가능성은 낮음(추정) |
| 웹 검색 | `"Bolla Aponte de Murano" fallo Cámara Criminal Correccional 1985 …` | 판결문 원문 없음 |
| 당시 신문 | Clarín 2005-06-28 회고 기사(아래 C1) 원문 열람 성공. La Nación 은 사이트 접속은 되나 이 사건 기사를 검색으로 찾지 못함. 1979~85 지면 원본(PDF·마이크로필름) 온라인 사본 못 찾음 | 판결 '날짜·내용'의 가장 가까운 근거는 Clarín 2005 |
| web.archive.org | 4회 시도(curl 3회 + WebFetch 1회). 프록시 기록: `web.archive.org:443 — ws_closed_mid_exchange`, WebFetch "unable to fetch" | **막힘.** archive.org 의 availability API 는 응답(스냅숏 없음). Clarín 원문이 살아 있어 보관본은 필요 없었음 |

→ 판결 내용(몇 건 유죄, 이유)은 **판결문이 아니라 언론 보도로만** 확인된다. 영상에서 "판결문에 따르면" 이라고 쓰지 않는다.

## 1. 출처 목록 (이번에 연 원문)

| 기호 | 출처 | 날짜 | 종류 | 비고 |
|---|---|---|---|---|
| C1 | Clarín, 「Hace veinte años condenaban a la "envenenadora de Monserrat"」 — https://www.clarin.com/ediciones-anteriores/hace-veinte-anos-condenaban-envenenadora-monserrat_0_Hk7GWtd10Yl.html | 2005-06-28 | 준1차(당시부터 보도한 신문의 20주년 회고) | 영어·스페인어 위키가 판결일 근거로 인용한 기사. **06-28 은 이 기사의 날짜이자 판결 날짜** |
| C5 | C5N, 「Los escalofriantes secretos de Yiya Murano…」 — https://www.c5n.com/sociedad/los-escalofriantes-secretos-yiya-murano-sus-amantes-la-politica-y-el-complice-que-le-dio-el-veneno-n119253 | 2023-07-29 | 2차(주요 언론, 자체 서술 + 아들 인터뷰) | 05-16·3부·80조 2항·México 1177 은 여기만. 공범 부분은 쓰지 않음 |
| I25 | Infobae — https://www.infobae.com/sociedad/2025/11/13/la-salvaje-vida-de-yiya-murano-la-mujer-que-enveneno-a-tres-amigas-y-se-rio-de-su-condena-en-la-mesa-de-mirtha/ | 2025-11-13 | 2차(주요 언론, 자체 서술) | |
| I06 | Infobae, 「La crudeza de Yiya Murano: "Sólo a dos personas he matado"」 — https://www.infobae.com/2006/04/12/248977-la-crudeza-yiya-murano-solo-dos-personas-he-matado/ | 2006-04-12 | 1차(본인 라디오 발언 인용) + 2차 | 본인 진술은 '본인 주장'으로만 |
| W-es | 스페인어 위키백과 Yiya Murano — https://es.wikipedia.org/wiki/Yiya_Murano | 2026-09-05 판 | 2차(위키, '출처 부족' 경고 붙음) | **Aire de Santa Fe·Canal26·Diario Uno 2019 기사는 이 문서 문장을 거의 그대로 옮김** → 독립 출처로 세지 않는다 |
| W-en | 영어 위키백과 Yiya Murano — https://en.wikipedia.org/wiki/Yiya_Murano | 2026-10-06 판 | 2차(위키, 출처 eMujer 2007·Farrell 2018) | 이번엔 열림 |
| A | Aire de Santa Fe — https://www.airedesantafe.com.ar/sociedad/quien-fue-yiya-murano-la-historia-la-envenenadora-que-mato-tres-mujeres-no-devolverles-el-dinero-prestado-n614472 | 2026-03-17 | 2차(W-es 계열) | |
| K26 | Canal26 — https://www.canal26.com/policiales/2025/11/11/estafo-a-sus-amigas-y-para-no-pagarles-las-enveneno-la-historia-de-yiya-murano-la-primera-asesina-serial-argentina/ | 2025-11-11 | 2차(W-es 계열) | |
| U19 | Diario Uno, 「Yiya Murano y sus "tecitos" del infierno」 — https://www.diariouno.com.ar/sociedad/yiya-murano-tecitos-infierno-10042019_rykJvT4Or | 2019-10-04 | 2차(W-es 계열 + 독자 보탬: 3부 판사 이름, 1993 감형) | |
| U25 | Diario Uno, 「…una tumba anónima en La Chacarita」 — https://www.diariouno.com.ar/sociedad/yiya-murano-la-envenenadora-monserrat-y-una-tumba-anonima-la-chacarita-n1498678 | 2025-11-17 | 2차 | 묘지 이야기는 쓰지 않음 |
| G | La Gaceta — https://www.lagaceta.com.ar/nota/999505/sociedad/dia-amigo-historia-yiya-murano-mujer-enveneno-sus-amigas.html | 2023-07-20 | 2차 | 석방일 1995-11-20 은 여기 |
| H | Buenos Aires Herald — https://buenosairesherald.com/society/crime/they-sat-down-for-tea-and-pastries-yiya-murano-served-them-cyanide-instead | 2025-11-29 | 2차(영어, 자체 서술) | |
| M | Misiones Online — https://misionesonline.net/2023/06/24/yiya-murano-senora-de-los-venenos/ | 2023-06-24 | — | **막힘**: HTTP 403, Cloudflare "Just a moment" 봇 확인. 우회 안 함 |
| C5M | C5N, Mirtha Legrand 99세 특집 — https://www.c5n.com/ratingcero/mirtha-legrand-cumple-99-anos-un-recorrido-los-momentos-mas-epicos-sus-almuerzos-n230062 | 2026-02-23 | 2차 | TV 장면 |
| LC | La Capital (Mar del Plata), Mirtha 98세 특집 — https://www.lacapitalmdp.com/mirtha-legrand-cumple-98-anos-un-repaso-por-sus-mejores-momentos/ | 2025-02-23 | 2차 | TV 장면 |
| a24 | a24.com — https://www.a24.com/trends/yiya-murano-causa-furor-el-streaming-el-estreno-una-nueva-serie-apenas-5-episodios-n1498195 | 2025-11-15 | 2차 | 화제 근거 |
| NF | Netflix 보도자료 — https://about.netflix.com/es/news/yiya-murano-muerte-a-la-hora-del-te-estrena-el-23-de-abril | 2026 | 1차(제작사 발표) | |
| C3 | Cadena3 — https://www.cadena3.com/noticia/plataformas/la-serie-sobre-yiya-murano-llega-a-un-canal-de-aire-como-verla_525830 | 2026-03 | 2차 | |
| OC | Otros Cines 리뷰 — https://www.otroscines.com/post/critica-de-yiya-murano-muerte-a-la-hora-del-te-documental-de-alejandro-hartmann-netflix | 2026 | 2차 | |
| NIKL | 국립국어원 「외래어 표기법」 — https://korean.go.kr/kornorms/regltn/regltnView.do?regltn_code=0003 | 현행 문화체육관광부 고시 제2017-14호(2017-03-28) | 1차(규범 원문) | |

## 2. 판결·날짜

| 항목 | 확인 결과 | 인용(원문 짧게) | URL | 1차/2차 | 판정 |
|---|---|---|---|---|---|
| 항소심 판결일 | **1985-06-28 이 가장 가까운 근거로 확인.** Clarín 2005: 그날 3부가 연방대법원 상고를 받아들이지 않아 종신형이 **확정**되고 체포 명령이 나감. 05-16 은 C5N 단독("revocó la sentencia"). 두 날짜는 '05-16 유죄 판결 → 06-28 상고 불허·확정'으로 맞춰 읽을 수 있으나, 05-16 을 받치는 두 번째 출처는 없음. Aire·Canal26·U19 의 06-28 은 W-es/Clarín 계열 | C1 "La resolución que la Sala Tercera de la Cámara del Crimen tomó el 28 de junio de 1985 fue breve; los jueces sencillamente rechazaron un recurso extraordinario de apelación. Por esa resolución, quedaba condenada a prisión perpetua por triple homicidio" / C5 "el 16 de mayo de 1985 la Sala Tercera … revocó la sentencia y condenó a Murano a la pena de prisión perpetua" | C1, C5 | 준1차 / 2차 | ⚠️ (06-28 = 확정일 ✅, 05-16 = 단일) → 자막 "1985년" 유지 |
| 항소법원 | 형사·교정 항소법원 3부(Sala III). 판사 José Massoni·Oscar Ocampo·Pablo Laoumugne(U19, 철자 미확인). Massoni 는 넷플릭스 다큐 인터뷰 명단에도 있음 | C1 "Sala Tercera de la Cámara del Crimen" / C5 "Sala Tercera de la Cámara Nacional de Apelaciones en lo Criminal y Correccional de la Capital Federal" / NF "Entrevistados: … José Massoni" | C1, C5, U19, NF | 준1차 / 2차 | ✅ |
| 몇 건 유죄 | **세 건 모두 + 사기.** 형법 80조 2항(독살 가중 살인)은 C5N 단독이나 Infobae 의 "homicidios calificados por envenenamiento" 가 같은 조항 | C1 "por triple homicidio" / I25 "culpable de los delitos de estafa y de tres homicidios calificados por envenenamiento" / C5 "el 80 inciso 2°" , "la estafa en tres ocasiones como concurso material" | C1, I25, C5 | 준1차 / 2차 | ✅(언론 기준, 판결문 미확인) |
| 항소심이 뒤집은 이유 | 원문에 구체적 이유 없음. W-es "pruebas sí eran suficientes"(출처 없음) 수준 | W-es "le fue levantada la absolución por considerarse que las pruebas sí eran suficientes" | W-es | 2차 | ⚠️ — 기획안 T4 는 계속 쓰지 않음 |
| 1심 무죄 | **1982년 6월 확인.** 06-15 은 C5N 단독. '1982-07' 은 이번에 연 원문 어디에도 없음 → 틀림. 판사 Ángel Mercado(C1·W-es 일부는 'Mercardo') | C1 "En junio del 82 el juez de Sentencia Angel Mercardo sorprendió al absolverla de todos los cargos y dejarla en libertad" / C5 "el 15 de junio de 1982 … Ángel Mercado, absolvió a Murano de los delitos de homicidio y estafa por falta de pruebas" | C1, C5, W-es | 준1차 / 2차 | 6월 ✅ · 06-15 ⚠️ · 07월 ❌ |
| 1심 무죄 이유 | 증거 부족 / 직접 목격자 없음 | C5 "por falta de pruebas" / I06 "la declararon inocente porque no había testigos directos" | C5, I06 | 2차 | ✅ |
| 재판 방식 | 당시 수도에는 구두 공판이 없었다(서면 절차) | C1 "Entonces en la Capital Federal no había juicio oral" | C1 | 준1차 | ✅ 참고 — S17 '법정' 장면은 일반형으로만 |
| 1982 무죄 뒤 석방 | 실제로 풀려났고 1985년 확정 때 다시 수감 | C1 "estaba libre, y se ordenó su captura … Pocos días después, Yiya, que ya había estado presa 3 años, volvió a la cárcel" | C1 | 준1차 | ✅ |
| 체포 1979-04-27 | 멕시코 거리 자택. C5N 은 México 1177 6층 21호 | C1 "El 27 de abril de 1979 la Policía fue detener a la señora de Murano a su casa de la calle México" | C1, C5, W-es, H | 준1차 / 2차 | ✅(경찰 기록은 미확인) |
| 석방 1995 | 연도는 여러 매체 일치(C1 은 '10년 만에'로 계산상 1995). 날짜 1995-11-20 은 La Gaceta 단독(기획안이 인용한 Misiones Online 은 봇 확인으로 막힘) | H "serving only 13 years before her release in 1995" / G "fue liberada el 20 de noviembre 1995" | H, I25, C5, G | 2차 | 연도 ✅ · 날짜 ⚠️ |
| 석방 근거 | **감형 + 2×1법** 이 C1(가장 가까움)·I25·G·W-es 계열. C5N 만 '감형 + 메넴 사면(indulto)', U19 는 '1993 메넴 감형(conmutó)'. 감형(conmutación)은 대통령 권한이라 '메넴 감형 + 2×1' 로 둘이 겹칠 수 있음(추정) | C1 "Por una reducción en la condena y el dos por uno pudo dejar la cárcel a los 10 años. A los jueces y empleados de Ejecución Penal que recalcularon su pena…" / C5 "una conmutación de pena junto a un indulto del presidente … Carlos Menem" | C1, I25, G, C5, U19 | 준1차 / 2차 | ⚠️ — 영상은 계속 사유 없이 "1995년 풀려났다" |
| 수감 합계 | 약 13년(1979-04~1982-06 약 3년 + 1985-07~1995 약 10년). '16년'(W-es·W-en·A·K26), '10년'(I06), '9년'(U19), '14년'(a24) 은 틀리거나 일부 기간만 센 것 | C1 "presa 3 años" + "a los 10 años" / I25 "Había pasado, en total, trece años en prisión" / OC "pasó en total unos 13 años en prisión" | C1, I25, H, OC | 준1차 / 2차 | ✅ 약 13년 / '16년' ❌ |
| 출생 1930 | 1930-05-20 코리엔테스. 출생 기록은 못 봄 | C5 "nacida un 20 de mayo de 1930 en Corrientes" / G "nació el 20 de mayo de 1930 en la ciudad de Corrientes" | C5, G, I25, W-es, W-en | 2차(다수 일치) | ✅ |
| 사망일 | **2014-04-26** 이 다수(아들 증언이 출처: W-es 본문이 Big Bang News 2016 인용). 06-23 은 Aire·Canal26 과 W-es 정보상자 — W-es 가 본문(04-26)과 정보상자(06-23)에서 스스로 엇갈림. 나이 83(04-26 기준과 맞음), Herald 는 84 | C5 "falleció el 26 de abril de 2014 en un geriátrico porteño a los 83 años" / I25 "murió el 26 de abril de 2014 a los 83 años" / A "falleció el 23 de junio de 2014" | C5, I25, U19, U25, G, W-en | 2차(1차는 아들 발언) | ✅ 04-26(사망 기록 미확인) · 06-23 ❌ |

## 3. 피해자 날짜 (자막에는 관계만 — 이웃·친구·육촌)

| 항목 | 확인 결과 | 인용 | URL | 1차/2차 | 판정 |
|---|---|---|---|---|---|
| ① 이웃 사망 2/10 vs 2/11 | 2/10(토) 오후 증상 → **2/11(일) 새벽 사망**이라는 W-es 서술이 두 날짜를 모두 설명. C1·W-en 은 2/10, C5·I25·K26 은 2/11 | C1 "Nilda Gamba, una vecina de Yiya había muerto el 10 de febrero" / W-es "El sábado 10 de febrero de 1979 … falleció el domingo a la madrugada" / C5 "falleció el 11 de febrero de 1979" | C1, W-es, C5, I25 | 준1차 / 2차 | ⚠️ — "2월 10~11일 밤" 또는 "2월 10일 밤"이 안전 |
| ② 친구 2/19 vs 2/22 | **2/22 = 발견일**(이웃 신고로 문을 땀). 2/19 는 C5N 의 사망일, W-en 은 "사흘 전에 드나드는 게 보였다". 사망일 자체는 미확정 | W-es "El 22 de febrero los vecinos … denunciaron … Al forzar la puerta encontraron el cadáver" / W-en "had been seen … entering and leaving Lelia's apartment three days earlier" / C5 "murió el 19 de febrero" | W-es, W-en, C5 | 2차 | ⚠️ — "2월 22일 발견" 은 ✅ 로 써도 됨 |
| ③ 육촌 3/24 | 3/24 확인. 건물 계단(복도)에서 쓰러짐 → W-es 계열과 본인 라디오 발언은 **병원으로 가는 구급차 안에서 숨짐** | C1 "el 24 de marzo de 1979, cuando Zulema de Venturini murió luego de desplomarse en la escalera de su edificio" / I06(본인) "me encuentro con mi prima en la escalera … la acompaño en la ambulancia … y ahí es cuando ella fallece" | C1, I06, W-es, C5 | 준1차 / 1차(본인) | 날짜 ✅ · '계단에서 숨짐' ⚠️ → "계단에서 쓰러졌다" |
| 거리 이름 | 육촌 = Hipólito Yrigoyen 거리, 친구 = Av. Belgrano 는 **W-en 에만** 있음(출처 eMujer 2007) | W-en "the stairs of the building on Hipólito Yrigoyen Street" | W-en | 2차 | ⚠️ — 지도(S06·S11)는 '도식'으로, 거리 이름 자막은 보류 권장 |
| '6주' | 2/10~11 → 3/24 = 41~42일. C5 "en poco más de un mes" | — | — | — | ✅ "6주 사이" 가능 |

## 4. 언론 재구성 항목 — 누가, 어떤 근거로 쓰는가

| 항목 | 확인 결과 | 인용 | URL | 독립성 | 판정 |
|---|---|---|---|---|---|
| 장례업체 의사가 진단서 서명 | **첫째(이웃)·둘째(친구)의 진단서**다. 셋째(육촌)는 "의사들이 심장마비로 판단"까지만 있고 장례업체 의사 이야기는 없음 → 기획안이 육촌에 붙인 것은 틀림. U19 는 "나중에 의사 한 명이 기소됐다"고 덧붙임(단독) | W-es "Yiya se dirigió al médico de la cochería, quien sí aceptó el trámite a cambio de una propina … 'paro cardíaco no traumático', fórmula que evitaba la autopsia" (첫째), "También en este caso el médico de la funeraria extendió el certificado" (둘째) / I25 같은 내용 / H "Yiya 'assisted' the women's families through the process of obtaining official death certificates" (첫 둘) / C1 육촌: "Los médicos dictaminaron 'paro cardíaco'" | W-es(+A·K26·U19 복사), I25, H, C1 | W-es 계열 1 + I25(문장 유사) + H(독자 서술) | 첫째·둘째 ⚠️(언론 재구성, 2~3계열 일치) · 육촌에 붙인 것 ❌ |
| 경비원 열쇠 | 경비원(portero/encargado)이 "무라노가 와서 서류와 작은 병을 들고 나갔다"고 증언한 것은 독립 출처 여럿(C1·C5·H). **'열쇠를 건넸다'** 는 W-es 계열과 W-en("열쇠 사본을 달라고 했다")만. C1 은 열쇠 언급 없음 | W-es "el portero … recordó haberle dado las llaves del departamento a Yiya minutos después del incidente … con el propósito de hacer unas llamadas a los familiares (las cuales nunca se hicieron)" / W-en "had casually asked for a copy of the keys" / C1 "El encargado recordó a una prima que, paquete de masas caseras en mano, había llegado cuando Zulema agonizaba, y había sacado del departamento un papel y un frasquito" | W-es, W-en, C1, C5, H | 증언 존재 = 독립 3+, 열쇠 = 2계열 | 경비원 증언 ✅ · 열쇠 ⚠️ · "전화하지 않았다" ⚠️(W-es·C5) |
| 유족이 사라진 약속어음을 알아챔 | 독립 출처 여럿 일치. C1 은 "딸들", W-es·C5 는 딸 한 명(실명은 쓰지 않음). 금액 20 millones de pesos ley(C1·C5·W-en) — 영상엔 안 씀. **I25 만 다른 판**: "이웃이 이상한 움직임을 보고 딸에게 알렸다", 딸이 "약속어음을 찾았다" | C1 "Las hijas de Zulema notaron que faltaba un pagaré por 20 millones de pesos ley" / H "a daughter of the deceased noticed that the IOUs Yiya had given Mema were gone" / I25 "Un vecino vio movimientos raros … Diana María Venturini encontró al menos un pagaré" | C1, H, C5, W-es, W-en, I25 | 독립 4+ | ✅ (I25 변형은 각주) |
| 이웃이 '그날 오후 차를 마셨다'고 의사에게 말함 | **W-es 계열에만**(A·K26·U19 는 복사). I25 는 "차를 마신 뒤 통증" 까지, '의사에게 말함' 없음. W-en 은 "전날 오후 배앓이를 할 때 무라노가 밤새 있겠다고 함" | W-es "ella recordó (al facultativo) haber tomado el té con Yiya Murano esa misma tarde" / I25 "sintió dolores agudos y náuseas después de tomar el té con Yiya" | W-es, I25, W-en | 1계열 | ⚠️ — "그날 오후 무라노와 차를 마셨다" 는 2계열, "의사에게 말했다" 는 1계열 |
| 부검: 육촌만 청산가리 | **엇갈림.** W-es 계열: 육촌 장기에서 'cianuro alcalino', 이웃·친구는 부패로 생기는 물질 때문에 결론 못 냄. **C1(Clarín 2005)·W-en(Farrell 2018 인용): 두 사람 몸에서도 청산가리 나옴**(W-en 은 변호인이 시료 문제로 다퉜다고 덧붙임). I25 "세 피해자 중 한 명의 부검에서 확인". 법원은 세 건 모두 유죄 | W-es "En el caso de Nilda y «Chicha», inhumadas en tierra, esa tarea no arrojaría resultados decisivos … en el cadáver de «Mema» … cianuro alcalino" / C1 "A las dos, Yiya les debía plata; en ambos cuerpos se encontró cianuro" / I25 "según se confirmó en la autopsia de una de sus tres víctimas, cianuro" | W-es, C1, W-en, I25 | 서로 반대인 독립 계열 2 | 육촌 청산가리 ✅ · 나머지 둘 ⚠️ 엇갈림 → S15 '결론 나지 않음' 단정 금지 |
| 셋 다 돈을 맡김, 약속어음 | ✅. 정기예금(plazo fijo)·높은 이자 약속. 다만 **육촌은 첫 투자를 이자와 함께 돌려받았다**(그래서 또 맡김) → "아무도 돌려받지 못했다" 는 틀림. 숨질 때 빚이 남아 있었다는 것은 ✅ | C5 "les había prometido … por un supuesto plazo fijo" / W-es "Luego del éxito de su inversión, decidió realizar otra" / U19 "Como fue devuelto con intereses, decidió hacer otra inversión" / C1 "A las dos, Yiya les debía plata" | C5, W-es, U19, C1, I25 | 독립 3+ | 맡김·어음 ✅ · "아무도 돌려받지 못함" ❌ |
| 찻상·과자 | 둘째 발견 현장에 생선·masas finas·차 한 잔(W-es 계열, I25, W-en). 3/24 에는 무라노가 **과자 꾸러미를 들고 왔다**(C1 "paquete de masas caseras", W-en "mysterious package … petit fours", 본인 I06 "con las masas"). 3/24 '찻상 위 과자 상자' 는 원문에 없음 | I25 "Cerca suyo, había masitas, una taza de té y también pescado" / C1 "paquete de masas caseras en mano" | W-es, I25, W-en, C1, I06 | 독립 3+ | 둘째 현장 ✅ · 3/24 꾸러미 ✅ · 3/24 찻상 ❌ |
| TV 토크쇼 | Mirtha Legrand 점심 프로그램. **1998 출연**은 C1 이 확인(무죄 주장). I25: **두 번** 출연. 연도는 1998(C1·U19·A), 2008(A 사진 설명만), H 는 "1979년의 17년 뒤" 로 1996 을 함의 → 과자 장면이 몇 년인지 ⚠️. **권한 것은 '과자(masitas)'** — 차를 권했다는 원문은 없음. H 는 반대로 "Legrand 가 과자를 권했다" 고 씀(I25·C5M·LC 와 어긋남) | C1 "En el 98 pudo proclamarse inocente por tevé, en un almuerzo de Mirtha Legrand" / I25 "Yiya le ofreció masitas e insistió para que las aceptara. Mirtha se rió, le dijo que estaba 'a régimen' y que 'las masitas engordan'" / C5M "'Jamás maté a nadie', aseguró Murano, que llevó una caja de masas al programa y las ofreció a la conductora" | C1, I25, C5M, LC, A, H | 독립 3+ | 출연 ✅ · 1998 ✅(최소 1회) · 과자 장면 연도 ⚠️ · '차와 과자' ❌ → '과자' |
| 무라노가 한 말 | "Jamás maté a nadie"(C5M, Mirtha 출연 때), "Nunca invité a nadie a comer"(C1, 1985 확정 때), "¡Yo no maté a nadie!"(C5), "Los asesinos nunca dicen la verdad"(I25, 기자에게) | 같음 | C5M, C1, C5, I25 | — | ✅(인용부호는 이 문장들만) |
| '끝까지 부인' | **공개적으로는 끝까지 부인** — 독립 출처 다수. 아들은 책에서 "자기에게 털어놓았다" 고 주장(확인 안 된 주장, 쓰지 않음) | C5 "Desde el inicio de la investigación hasta su fallecimiento, Yiya clamó su inocencia … nunca reconoció los hechos públicamente" / I25 "hasta el fin de sus días, se la pasó negando su culpabilidad" / I06(본인, 2006) "No soy culpable de nada" | C5, I25, C1, I06, H | 독립 4+ | ✅ "공개적으로는 끝까지 부인했다" |

## 5. 화제 근거

| 항목 | 확인 결과 | 인용 | URL | 판정 |
|---|---|---|---|---|
| a24 "열풍" 기사 | 원문 확인. 수치 없음, 단일 기사 | a24 "El impacto de la serie se extendió rápidamente a redes sociales y medios digitales." | a24 | ✅(수치 없음) |
| Flow 드라마 2025-11-13 | 확인 | a24 "se estrenó el jueves 13 de noviembre de 2025" | a24, I25, W-es | ✅ |
| eltrece 2026-03-04 21:15 | 확인 | C3 "a partir de este miércoles 4 de marzo a las 21.15" | C3 | ✅ |
| 넷플릭스 다큐 2026-04-23 (BAFICI 04-17) | 확인. 인터뷰 명단에 아들·항소심 판사(Massoni)·**피해자 쪽 가족 성씨**(Venturini·Ayala) 포함 → 유족 실명 쓰지 않는 규칙 재확인 | NF "se estrenará globalmente en Netflix el 23 de abril … proyección especial el 17 de abril" | NF | ✅ |
| X(트위터) 검색 | 로그인 없이 JS 껍데기만 옴(본문·수치 없음) | — | https://x.com/search?q=yiya%20murano | 막힘(로그인 필요) |
| TikTok 해시태그 | 'Log in'·captcha 화면, 수치 없음 | — | https://www.tiktok.com/tag/yiyamurano | 막힘(로그인·봇 확인) |
| Reddit r/argentina | JS 봇 확인 화면 → 우회 안 함 | — | https://www.reddit.com/r/argentina/search/?q=yiya+murano | 막힘 |
| Taringa | JS 껍데기, 결과 없음 | — | https://www.taringa.net/search?q=yiya%20murano | 확인 못 함 |
| Google Trends | HTTP 429 | — | trends.google.com | 막힘 |

## 6. 한글 표기

| 항목 | 확인 결과 | 인용 | URL | 1차/2차 | 판정 |
|---|---|---|---|---|---|
| 스페인어 y | 국립국어원 원문의 「표 2 에스파냐어 자모와 한글 대조표」: y 는 모음 앞 '이*', 각주로 뒤 모음과 합쳐 1음절. 제3장 제4절(에스파냐어 표기 세칙)에 y 에 대한 별도 규정은 없음. → Yi-ya = '이'(y+i) + '야'(y+a) = **이야** | NIKL "y 이* ― yungla 융글라" , "* ll, y, ñ, w의 '이, 니, 오, 우'는 다른 모음과 결합할 때 합쳐서 1 음절로 적는다." | NIKL | 1차 | ✅ '이야' (단, 'yi' 를 직접 보여 주는 용례는 표에 없음) |
| 고시 번호 | 현행은 **문화체육관광부 고시 제2017-14호(2017-03-28 시행)**. 기획안의 제2014-43호는 이전 판(같은 페이지의 연혁에 있음) | NIKL "외래어 표기법[시행 2017. 3. 28.] 문화체육관광부 고시 제2017-14호" | NIKL | 1차 | ⚠️→ 고침(번호만) |

## 7. 널리 퍼진 틀린 이야기 (이번에 원문으로 확인)
- **'06-28 은 다른 매체의 오기'** 가 아니다 — 06-28 은 Clarín 2005 가 쓴 3부의 상고 불허·확정일. Clarín 기사 날짜도 06-28 이라 헷갈리기 쉽다.
- **'16년 복역'**(W-es·W-en·Aire·Canal26) ❌ — 약 13년.
- **'2014-06-23 사망'**(Aire·Canal26, W-es 정보상자) ❌ — 04-26(다수).
- **'TV 에서 차를 권했다'** ❌ — 과자(masitas)를 권했다. Herald 의 '진행자가 과자를 권했다' 도 다른 매체와 반대.
- **'장례업체 의사가 셋째의 진단서도 썼다'** ❌ — 원문은 첫째·둘째.
- Aire de Santa Fe·Canal26·Diario Uno 2019 는 스페인어 위키 문장을 그대로 옮긴 것이라 **세 매체가 같은 말을 해도 독립 확인이 아니다.**
- Infobae 2006 "아들이 경찰에 넘겼다" — 다른 어느 원문에도 없음. 쓰지 않음.

## 8. 막힌 곳
- web.archive.org: 4회 실패(`ws_closed_mid_exchange`, WebFetch 불가). archive.org availability API 만 응답.
- misionesonline.net: 403 Cloudflare 봇 확인 — 우회 안 함.
- X·TikTok·Reddit: 로그인/봇 확인 — 우회 안 함. Google Trends 429.
- SAIJ: 넓은 검색어는 502, `view-document` 는 간헐 503(재시도로 열림).
- CSJN 판례 검색: JS 앱이라 curl 질의 못 함.
- 1979~85 신문 지면 원본(Clarín·La Nación 아카이브 PDF): 온라인 사본 못 찾음.
