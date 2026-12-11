# 12월 9일(수) 액션플랜

**22:59 서울 기준.** 새 MolmoBot은 팀 최고 대비 로컬 성공 3/5→4/5, 종이팩 1점 유지였다. 12세션 동시 요청 36건 중 2건이 15초를 넘어 공식 제출을 보류했다. 수정 이미지 `9da8fdaf57f4`는 CPU 테스트 6건을 통과했다. Alpamayo는 첫 실행에서 시뮬레이터 재질 로딩 오류를 발견해 미채점으로 남기고, 22:58에 같은 배치·순서로 재시작했다. [혼합 요청 결과](/home/aiagent/demo_gen/robolab_dec09/molmo-successor-5s98le0w/guard-bf4900e98b8a-load/result.json)

## 22시 이후 개선 후보 제작과 검증

- [x] **공식 실패 장면 다섯 곳과 실행 시간을 대조했다.** #79 카드 놓기에서 팀 최고와 19:24 제출본의 요청 왕복 시간 중앙값은 0.74초와 1.23초였다. 제출본은 카드를 목표 위로 옮겼으나 40초 종료까지 손을 열지 않았다. #1665·#276은 카메라 순서가 같아도 인양에 실패했다. 다섯 장면에서 제출본의 추론 응답 87건은 모두 15초 이내였다. [궤적 대조](../../JOURNAL.md#12월-9일-2211--공식-감점-장면-다섯-곳의-궤적-대조) · [공식 응답시간 집계](/home/aiagent/demo_gen/robolab_dec09/carton-official-f42eff34/molmo-five-rpc-timing.json)
- [x] **22:19 MolmoBot 새 후보 빌드와 CPU 검증.** 16개 예측 중 처음 12개의 그리퍼 명령이 모두 같은 경우 기본 반환 길이를 8→12로 늘렸다. 기존 손 열기 처리와 종이팩 π0.5·MolmoAct2 정책을 보존했다. 부모 레이어 43개가 모두 일치하고 CPU 테스트 3건을 통과했다. 로컬 이미지 `phail-local/team-best-carton:molmobot-steady12-dec09` (`bf4900e98b8a`). [빌드·테스트](../../../docker/molmobot-steady-grip/build.sh)
- [x] **팀 최고·19:24 제출본·새 후보를 같은 장면에서 15회 비교했다.** 공식 지연을 반영한 카드·머그·숟가락에서 두 대조군은 각각 1/3, 후보는 2/3이었다. 카드만 새로 성공했고 머그는 세 모델 모두 실패했다. 별도 연습 배치 두 곳은 세 모델 모두 2/2였다. [장면별 점수·물리 상태·성공 시각](/home/aiagent/demo_gen/robolab_dec09/molmo-successor-5s98le0w/closed-loop-comparison.json)
- [x] **22:51 후보 제출 보류를 결정했다.** 종이팩 1점 유지, 혼합 요청 36건 중 34건이 15초 이내였다. 펜 지시 두 건이 각각 15.23초와 15.52초 걸렸다. [종이팩 원점수](/home/aiagent/demo_gen/robolab_dec09/molmo-successor-5s98le0w/guard-bf4900e98b8a-carton/result.json) · [요청별 측정](/home/aiagent/demo_gen/robolab_dec09/molmo-successor-5s98le0w/guard-bf4900e98b8a-load/calls.jsonl)
- [ ] **혼합 동시 요청을 개선한다.** 대기 중인 요청의 전문가 가중치 교체 횟수를 줄인 `9da8fdaf57f4`를 빌드했고, CPU에서 실제 요청 처리 경로 등 6개 테스트를 통과했다. Alpamayo 평가가 끝나면 같은 5장면·종이팩·12세션 3라운드로 재검증한다. [검증 설계](/home/aiagent/demo_gen/robolab_dec09/molmo-mixed-queue-_ck7w0z7/design.json)

## 제출 후 개선 계획

다른 209회의 점수가 팀 최고와 같을 때, 종이팩 한 과제를 0점에서 1점으로 올리면 종합은 43.33%에서 43.81%가 된다. 종이팩 교정과 함께 여러 장면에서 반복되는 집기·놓기 실패를 조사한다. [공식 과제별 원점수](/home/aiagent/demo_gen/robolab_dec08/best-three-official-w02etnpj/per-task-final-best-flux.csv)

- [x] **우유팩 운반에서 두 실패 징후를 찾았다.** 실패 배치에서는 닫기 명령 중 두 차례 접촉이 끊겼다. 마지막 운반에서는 팩이 통 중심에서 수평으로 30.1cm 떨어진 48.17초에 잠깐 열기 명령이 나왔고 팩이 떨어졌다. 성공 배치에서는 69.43초에 열기 명령과 첫 통 안 판정이 함께 기록됐다(수평 거리 15.7cm). 두 거리값은 해당 장면의 관찰값이다. [두 배치 원본 궤적](/home/aiagent/demo_gen/robolab_dec09/best-carton-pairs-rev2-rt69cxxx/runs) · [재채점 결과](/home/aiagent/demo_gen/robolab_dec09/best-carton-pairs-rev2-rt69cxxx/audit-scores.json)
- [ ] **우선 우유팩을 통까지 운반하는 동작 하나를 교정한다.** 두 배치의 영상을 접촉 상실·열기 시점에 맞춰 본다. 운반 중 미끄러짐과 통에 닿기 전 열기를 나눠 표시하고, 추가 시연에서도 먼저 반복되는 한 가지에 대해 성공·회복 시연을 수집한다. 같은 학습량으로 교정 시연을 쓴 모델과 기존 시연만 쓴 대조군을 비교한다. 정책 입력은 영상·로봇 상태·지시문으로 유지하고, 시뮬레이터의 물체 좌표와 접촉값은 사후 분석에만 쓴다.
- [ ] **새 종이팩 배치 4개에서 교정 효과를 판정한다.** 학습과 진단에 쓰지 않은 시드를 먼저 고정한다. 팀 최고·19:24 제출본·교정본을 같은 초기 물리 상태·카메라 순서·90초 제한에서 총 12회 실행하고 모델 순서는 배치마다 바꾼다. 주스팩 투입, 우유팩 투입, 두 팩 완주를 각각 기록한다. 다음 후보의 로컬 선별 목표는 제출본 대비 완주 1회 이상 증가, 제출본이 완주한 배치와 주스팩 투입에 성공한 배치에서 새 손실 0건이다.
- [ ] **여러 장면에 적용할 다음 개선을 고른다.** 전날 대표 모델이 팀 최고보다 감점된 MolmoSpaces #0(늦은 인양), #1665(인양 높이 부족), #29(놓은 뒤 유지 실패)를 대조한다. 팀 최고는 #0·#1665에서 각각 1점을 재현했다. 기동 문제로 미채점된 전날 대표 모델의 두 시험과 #29 양쪽 모델 시험을 마친다. #595·#79도 과거 기록과 대조한다. 팀 최고도 실패한 서로 다른 장면 두 곳 이상에서 같은 원인이 재현되면, 해당 동작 하나를 교정 대상으로 올린다. [공식 궤적과 로컬 재현 기록](/home/aiagent/demo_gen/robolab_dec09/molmo-three-pairs-bLxwb6Yv/experiment-notes.md)
- [x] **Alpamayo 첫 접촉 전 접근·재접근을 집중 학습했다.** 학습용 10배치에서 접촉 직전 관측 193개의 비중을 높이고 대조군과 각각 308회 갱신했다. 시험 배치 두 개의 평균 접근 관절 오차는 0.01251→0.01201rad였다. [학습·오프라인 평가](/home/aiagent/demo_gen/robolab_dec09/alpamayo-first-contact-jXlymHFm/results.json)
- [x] **Alpamayo 교정본을 미사용 배치 4개에서 비교했다(23:41).** 같은 시작 상태·60초 제한에서 교정본과 대조군은 모두 접촉·인양·투입 0/4였다. 사전 채택 기준을 충족하지 못해 통합을 보류했다. [고정한 평가 배치와 순서](/home/aiagent/demo_gen/robolab_dec09/alpamayo-contact-blind-bdc3efrt/preregister.json)

## 제출 1순위 · 팀 최고 원본 + 종이팩 전용 π0.5

- [x] **원본과 대조군 확정.** 팀 최고 제출 `7779620e87e38fda`를 양쪽 기준으로 고정했다. 종이팩은 지난 공식 평가에서 팀 최고 0점, 전날 3과제 변경 모델 0.5점이었다. [전날 공식 성적](../../JOURNAL.md#12월-8일-1850--투입-3과제-후보-공식-채점-완료)
- [x] **첫 이미지 빌드와 시험 설계.** 앞쪽 38개 레이어가 팀 최고와 모두 일치한다. 종이팩 기본 지시만 π0.5로 보내는 분기와 오류 처리에 대한 CPU 테스트 4건을 통과했다. 미사용 배치 두 개와 실행 순서도 고정했다. [첫 이미지 명세](/home/aiagent/demo_gen/robolab_dec09/team-best-carton-ShyKYl/image-receipt.json) · [사전 고정한 시험](/home/aiagent/demo_gen/robolab_dec09/best-carton-pairs-45g6gg4d/prereg.json)
- [x] **메모리 수정본 빌드 및 CPU 테스트.** 첫 이미지에서 RAM에 중복 적재한 6.46GB의 가중치를 파일에서 읽도록 변경했다. 수정 이미지 `0f10fd166746`를 빌드했고 CPU 테스트 8건을 통과했다. 실제 모델 32개 블록에서 가중치 복원 전후 해시도 일치했다. [빌드 명세](/home/aiagent/demo_gen/robolab_dec09/team-best-carton-mmap-dh0oLSlY/image-receipt.json) · [테스트 결과](/home/aiagent/demo_gen/robolab_dec09/team-best-carton-mmap-dh0oLSlY/cpu-tests.log)
- [x] **종이팩 재시험 설정 복구.** 첫 원본 시험은 장면 초기화 중 미채점으로 끝났다. 누락된 초기 위치 변동 2.5cm와 회전 변동 0°를 복구하고, 두 배치와 실행 순서를 다시 확인했다. [수정 기록](/home/aiagent/demo_gen/robolab_dec09/best-carton-pairs-rev2-rt69cxxx/revision.json)
- [x] **24GB GPU에서 수정본 기동 완료.** 기동 97.32초, 유효 응답 44/44건, 메모리 부족 종료 0회였다. GPU 메모리는 최대 21,240MiB, 컨테이너 메모리는 파일 캐시 포함 최대 33.19GiB였다. [GPU 검증 결과](/home/aiagent/demo_gen/robolab_dec09/team-best-carton-mmap-dh0oLSlY/gpu-verification.json)
- [x] **종이팩 두 배치에서 팀 최고와 수정 후보의 직접 비교를 마쳤다.** 첫 배치 0→0점, 둘째 배치 0→1점으로 합계는 0/2→1/2점이었다. 두 모델의 초기 물리 상태는 일치했고 첫 영상 픽셀에는 차이가 있었다. [로컬 재채점](/home/aiagent/demo_gen/robolab_dec09/best-carton-pairs-rev2-rt69cxxx/pair-results.json)
- [x] **MolmoSpaces #79 기존 성공 재현.** 같은 물리 초기 상태에서 두 카메라 순서 모두 팀 최고와 수정 후보가 각각 1점을 받았다.
- [x] **혼합 12세션 응답 시간 검증.** 24GB GPU 한 장에서 12건 동시 요청을 3회 실행했다. 36/36건 모두 15초 이내였고 최장은 13.679초였다.

## Alpamayo 학습과 평가 결과

- [x] **Alpamayo 후속 학습 완료.** 교정 배치 두 개에서 관측 74개·명령 291개를 추가했다. 기존 모델, 동일 횟수로 재학습한 대조군, 교정 모델의 가중치를 고정했다.
- [x] **Alpamayo 독립 평가 6/6회 채점 완료.** 두 배치에서 기존 모델·재학습 대조군·교정 모델이 모두 0점이었다. 재학습 대조군은 한 배치에서 바나나를 5.09cm 들어 운반했지만 그릇에 놓지 못했다. [평가 결과](/home/aiagent/demo_gen/robolab_dec09/alpamayo-loss-followup-TSiYgt/summary.json)
- [x] **Alpamayo 그리퍼 전환 학습과 오프라인 재검산.** 종이팩 GPU 시험과 동시에 CPU에서 새 행동 예측기와 대조군을 학습했다. 고정 시험 배치 두 개에서 전환 명령 정답은 116/247→130/247이었다. 추가 정답 14건은 모두 닫기였고 열기는 두 모델 모두 0/28이었다. [시험 결과](/home/aiagent/demo_gen/robolab_dec09/alpamayo-grip-transition-tpzlhu5k/results.json)
- [x] **새 Alpamayo 후보와 대조군을 두 배치에서 비교했다.** 18:40에 4/4회 채점을 마쳤다. 두 모델 모두 두 배치에서 바나나에 접촉하지 못해 합계 0/2점이었다. [배치별 평가 결과](/home/aiagent/demo_gen/robolab_dec09/alpamayo-grip-pairs-iizswcrc/summary.json)

## 새 논문을 적용한 훈련 계획

- [x] **Spirit과 FAR의 학습·평가 순서를 확정했다.** 오늘 사용한 기준 모델, 시연 분할, 독립 배치와 채택 기준을 주간 연구플랜에 반영했다. [세부 훈련 계획](2026-12-08-stage2-model-research.md#12월-9일-추가--spirit과-far-훈련-계획)
- [ ] **Spirit v1.8-Franka를 팀 최고와 비교한다.** 저장 공간 확보 후 카메라 순서·그리퍼·좌표 변환·24GB 단독 추론을 검증한다. 집기·놓기·연속 투입에서 기본 성능을 측정한 뒤 실패 구간을 집중 학습한다.
- [ ] **Alpamayo에 FAR 방식의 행동 출력층을 학습한다.** 고정 영상 특징과 같은 시연에서 현재 출력층과 4행동 L1 회귀 출력층을 비교하고, 미사용 배치에서 접촉·인양·목표 안착을 채점한다.

## 후속 연구와 이월 항목

<!-- daily-plan:imported -->

- [ ] **Droid Mini와 어려운 집기·놓기.** Droid Mini 18장면 중 남은 감점 사례와, 두 정책 비교 24장면 중 남은 15장면에서 회복·손실을 기록한다. [전일 장면별 진행](2026-12-08-daily-actions.md)
- [ ] **교정 시연과 π0.5 학습.** 바나나 12078과 그릇→회색 통의 성공·개입 후 회복·미회복 시연을 구분하고 713901은 평가용으로 보존한다. 10~11일에는 원본·성공 시연만 학습·교정 혼합 학습을 새 배치에서 비교한다. C계열의 π0.5 적재만 한 경우와 실제 호출한 경우도 기존 성공 과제에서 대조한다.
- [ ] **네 부문 점수와 월드모델.** 공개 표준 과제의 회복·손실을 합산한다. MolmoSpaces lab 장면 팩과 RoboLab lab 55개 과제 클래스를 확보한 뒤 네 부문을 비교한다. 투입 실험의 관측·후보 행동·결과를 보존해 월드모델 선택과 고정 정책을 미사용 배치에서 대조한다.
- [ ] **FLUX V2는 별도 후보로 검증한다.** 24GB A5000의 BF16 혼합 시험은 15초 내 6/12건이었다. V2 이미지(`sha256:2765a291c21cf76a08ec61891a92d0d3f2766abea46cadc7909d4a615cc53a25`) 등록과 최대 0.1크레딧 비공개 기동은 각각 사용자 승인 후 진행한다. FP8r 환경에서 기존 세 정책과 FLUX를 섞어 1·4·12세션 지연을 확인한다. [FLUX 비공개 시험의 장비 조건](../../flux-private-session-limits-2026-12-06.md)

## 제출 판단과 마감 · 서울 시각

- [x] **19:24 종이팩 후보 공식 제출.** 검증한 다이제스트로 공식 평가 1회를 접수했다. 제출 ID `2d7f1fb2809c8ad4`, 접수 시 상태 `pending`, 오늘 잔여 3회. [팀 최고 비교와 제출 근거](../../JOURNAL.md#12월-9일-1924--종이팩-전용-π05-공식-제출과-팀-최고-모델-비교)
- [x] **21:40 공식 채점과 팀 최고 대비 과제별 분석 완료.** 종이팩은 원점수 +1, 나머지 209회는 −4.333점이었다. 팀 최고 대비 15개 과제에서 상승, 19개에서 하락, 176개에서 동점이었다. [최종 채점 분석](../../JOURNAL.md#12월-9일-2140--종이팩-제출-공식-채점-완료)
- [x] **22:00 두 번째 제출 검토 완료 · 접수 보류.** 우유팩 교정본 빌드와 미사용 배치 4개의 비교 결과가 없어 제출할 새 개선 후보가 없었다. 09:00 이후 공식 접수는 19:24의 1건, 잔여 3회다. 후속 교정본의 종이팩 완주·기존 성공 유지, #79 두 카메라 순서, 24GB 혼합 요청 36건의 15초 기준 검증은 미완료로 이월한다.
- [ ] **서버 자원 확보.** 남은 평가에 쓸 GPU·호스트 RAM·디스크를 확인하고, 재부팅 전에 FLUX V2 신규 레이어 3개의 보존 위치를 확보한다.
- [x] **23:00 연구일지 마감.** 공식 1회 성적, 두 로컬 모델의 성공과 지연, Alpamayo 미채점·재시도 및 자원을 기록했다. [마감 기록](../../JOURNAL.md#12월-9일-2300--연구-마감-시점의-실행-상태)
- [x] **다음 날 액션플랜을 작성한다.** 12월 10일 00:00에 미완료 체크박스를 이월한다. <!-- daily-plan:handoff -->

## 23:00 KST 마감

<!-- daily-plan:closed -->
마감 시 체크리스트 기준 완료 23개, 미완료 12개. 미완료 항목은 자정에 다음 날짜 계획으로 이월한다.

## 23시 마감 이후 후속 결과

23:17에 지연 수정본 `9da8fdaf57f4`의 첫 24GB 실측을 끝냈다. 이전 후보 34/36건·최장 15.52초에서 수정본 36/36건·최장 6.28초로 개선됐다. 44건의 정책 분기가 모두 일치했다. 같은 수정 이미지로 카드·종이팩과 나머지 장면을 재검증한다. [혼합 요청 결과](/home/aiagent/demo_gen/robolab_dec09/molmo-mixed-queue-_ck7w0z7/priority/guard-9da8fdaf57f4-load/result.json)

23:26에 수정본으로 카드 놓기 1점을 다시 얻었으나, 이전 양성 종이팩 배치는 1→0점이었다(원시 진척값 0.5, 최종 완주 실패). 제출 판단은 보류했다. 팀 최고가 공식 0점인 노란 블록 쌓기와 원점수 ⅓인 큐브·블록 통 정리를 각각 기존 π0.5 분기로 확장해 팀 최고·지연 수정본·새 후보를 비교한다. [카드 재현](/home/aiagent/demo_gen/robolab_dec09/molmo-mixed-queue-_ck7w0z7/scheduled-79-left-right.json) · [종이팩 원점수](/home/aiagent/demo_gen/robolab_dec09/molmo-mixed-queue-_ck7w0z7/guard-9da8fdaf57f4-carton/result.json) · [새 배치 비교 설계](/home/aiagent/demo_gen/robolab_dec09/expanded-stack-triples-rivYO4ye/manifest.json)

23:31에 두 번째 동시 부하 시험도 36/36건·최장 7.32초로 통과했고, 종이팩 보존 실패로 지연 수정본의 공식 제출을 보류했다. 새 두 과제 변경본 `d2f7212aa619`의 노란 블록·큐브 통 정리·기존 과제 검증은 팀 최고와 지연 수정본을 기준으로 진행한다. [근거와 과제별 득실](../../JOURNAL.md#12월-9일-2331--제출-보류와-공식-최고-기록을-넘길-후보-탐색)

23:41에 Alpamayo 로봇 평가 8/8회를 마쳤다. 두 모델 모두 새 배치 네 곳에서 접촉 0, 최종 점수 0/4였다. 노란 블록 신규 배치 비교로 GPU를 인계했다. [실측 결과](/home/aiagent/demo_gen/robolab_dec09/alpamayo-contact-blind-bdc3efrt/summary.json)

23:53에 노란 블록 첫 신규 배치의 세 이미지 채점이 끝났다. 팀 최고 0점, 지연 수정본 0점, 두 과제 변경본 1점이었다. 두 번째 신규 배치는 평가 중이다. [같은 초기 상태의 채점 결과](/home/aiagent/demo_gen/robolab_dec09/expanded-stack-triples-rivYO4ye/combined-results.json)

<!-- daily-plan:next -->
[다음 날 액션플랜](2026-12-10-daily-actions.md)
