# 12월 11일(금) 액션플랜

[전일 마감 기록](2026-12-10-daily-actions.md)

**마감 결정** — 17:06에 `full-home-ownlock-dec11`이 47.52%로 최종 후보가 됐다. 아래 시각별 판단은 당시 기록이다. 12일에는 같은 이미지를 다시 내지 않고 [제출 계획](2026-12-12-stage2-submission.md)에 따라 상태를 확인한다.

공식·비공개 이미지 제출은 매 건 사용자 승인 후 접수한다. 신규 후보는 11:00, 복구 이미지는 22:00 KST에 승인을 요청한다. [제출 절차](../../SETUP.md#7-제출)

## 이월 작업

<!-- daily-plan:imported -->

- [x] **π0.5 정밀도 비교를 완료했다.** 06:23:56에 네 번째 배치 결과를 검증했다. 네 배치 모두 같은 배치·시드로 비교했다. BF16과 4·8비트 혼합 모두 3/4배치를 완주했고, 부분점수 포함 합계는 BF16 3.5/4점, 혼합 3/4점이었다. [배치별 결과](/home/aiagent/demo_gen/robolab_dec11/precision/paired-results.json)
- [x] **FLUX V2 신규 레이어 3개의 영구 보존 위치를 확보했다.** 05:15 비공개 Hugging Face 커밋 `38eab865a76f`에서 10,758,648,178바이트를 전부 다시 읽어 세 파일의 SHA-256을 검증했다. 런타임 레이어는 ext4에 복원했다. 평가 서버는 A5000 두 장, 호스트 가용 RAM 33GiB, 루트 디스크 여유 1.5GiB다. [검증 기록](/home/aiagent/demo_gen/robolab_dec11/flux-preservation/remote-readback.json) · [복원 절차](/home/aiagent/demo_gen/robolab_dec11/flux-preservation/RECOVERY.md)

## 오늘 작업

- [x] **두 과제용 상주 후보 이미지를 준비했다.** H1에서 공식 점수가 오른 노란 블록 쌓기와 큐브·블록 통 정리에만 홈 자세에서 혼합 정밀도 π0.5를 선택한다. 로컬 매니페스트 `sha256:5750df4373c9835cb4f261424d07d4a4b6e1168b4566e257dff8e6625a2d036e`를 고정했다. 관측 484건에서 분기를 확인했고, 별도 lab 지시문 110건 모두 팀 최고 정책을 선택했다. 등록할 파일은 45,186바이트다. [분기 검사](/home/aiagent/demo_gen/robolab_dec11/targeted-resident/route-audit.json) · [등록 전 확인](/home/aiagent/demo_gen/robolab_dec11/targeted-resident/registry-preflight.json)
- [x] **팀 최고 모델과 두 과제 비교 및 12세션 부하 시험 완료.** 노란 블록 쌓기는 양쪽 0점, 큐브 정리는 후보 1점·팀 최고 0점이었다. 국자 놓기는 양쪽 모두 성공했다. 36건 모두 15초 안에 응답했지만 MolmoAct2의 중앙 응답시간 증가율이 19.8%로 허용치 10%를 넘어 05:50 제출 보류를 확정했다. 공식·비공개 제출 0회. [최종 판정](/home/aiagent/demo_gen/robolab_dec11/targeted-resident/readiness.json)

- [x] **첫 수정 후보의 12세션 부하를 팀 최고 및 기존 후보와 다시 비교했다.** 같은 A5000 한 장에서 이미지마다 36건씩 세 번 측정했다. 외부 워커 두 개를 한 대기열에 둔 후보는 팀 최고 대비 세 번 모두 지연 기준을 충족했다. 기존 후보 대비 MolmoAct2 중앙값은 2.117초에서 1.535초로 줄었고 π0.5는 1.137초에서 2.394초로 늘었다. [측정 조건](/home/aiagent/demo_gen/robolab_dec11/latency-improvement/wire/protocol.md) · [반복 측정 결과](/home/aiagent/demo_gen/robolab_dec11/latency-improvement/wire/results-champion-existing-shared-fifo.md)
- [x] **08:56 대기열 공유 후보를 제출 1순위로 선정했다.** 같은 세 장면의 로컬 점수는 팀 최고 1/3, 기존 후보 2/3, 수정 후보 3/3이었다. 수정 후보는 12세션 부하 시험 세 번 모두 팀 최고 대비 지연 기준을 통과했고 108건의 최장 응답은 3.729초였다. 동시 실행을 두 모델로 제한한 별도 후보는 π0.5가 1.112초로 빨라졌지만 MolmoAct2가 팀 최고보다 11.6% 느려 제외했다. 선택한 태그는 `phail-local/h3-home-resident:shared-workers-dec11`다. [세 장면 결과](/home/aiagent/demo_gen/robolab_dec11/latency-improvement/behavior/faf5d9a9ffca/summary.json) · [네 이미지 비교](/home/aiagent/demo_gen/robolab_dec11/latency-improvement/wire/results-champion-existing-shared-fifo-two-slots.md)
- [x] **10:37 KST 사용자 승인으로 `shared-workers-dec11` 공식 제출 완료.** 접수 번호는 `10d056bbf52fbf06`이며, 플랫폼이 반환한 이미지 해시가 승인한 매니페스트와 일치했다. 공식 제출 목록에서 채점 대기(`pending`)를 확인했다. 오늘 공식 제출 1회, 비공개 제출 0회다. [공식 접수 영수증](/home/aiagent/demo_gen/robolab_dec11/latency-improvement/official/official-receipt.json)
- [x] **13:20 KST 공식 210회 채점 결과를 연구일지에 기록했다.** `shared-workers-dec11`은 41.43%로 팀 최고 43.33%보다 1.90%p 낮았다. [공식 제출 페이지](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=10d056bbf52fbf06)
- [x] **12월 12일 액션플랜을 작성하고 후속 결정에 따라 이월 항목을 정리했다.** <!-- daily-plan:handoff -->

## 최종 모델 액션플랜 · 연구일지 전체 검토 (11:15 KST)

연구일지 154개 절을 ruflo 의미 검색 메모리(`phail-journal`, 237개 항목)에 색인했다. 공식 Stage 2 결과 7건의 과제별 원자료를 한 표로 묶어 검토했다. [과제별 패널](/home/aiagent/demo_gen/robolab_dec11/official-panel/panel.csv) · [분석 코드](/home/aiagent/demo_gen/robolab_dec11/official-panel/analyze.py)

**검토 결론.**

- **팀 최고 43.33%는 운이 좋았던 한 번의 채점이다.** 같은 이미지를 다시 채점하자 41.78%가 나왔고 210개 과제 중 31개의 결과가 바뀌었다. 팀 최고 계열 6회(팀 최고, 재채점, C2, 노란 블록, 투입 3과제, 종이팩)는 41.74~43.33%에 모여 있다. 7회를 합친 과제별 평균은 **41.79%**, 실행 간 표준편차는 약 **1.4%p**다. 후보는 43.33%가 아니라 이 분포와 비교한다.
- **변동 범위를 벗어난 후보는 H1(38.51%) 하나다.** H1은 팀 최고 계열이 4회 모두 성공한 과제 4건을 잃었다. π0.5를 함께 올린 투입 3과제·종이팩 제출은 그런 과제를 하나도 잃지 않았다. π0.5를 상주시키는 것만으로 생기는 체계적 손실은 공식 자료에서 보이지 않는다.
- **π0.5 목표 과제의 공식 이득은 반복해서 나타난다.** 큐브·블록 통 정리 0.33 → 0.75·0.875, 종이팩 0 → 0.5·1·0.5, 노란 블록 0 → 1·0.5. 합치면 약 +1.5점(+0.7%p)이다. 실행 간 변동보다 작아 한 번의 종합 점수로는 드러나지 않는다.
- **10위(약 58%)까지는 약 34점이 필요하다.** 항상 0점인 과제가 73개다. 남은 2.5일 동안 경로 조정으로 메울 수 없는 차이다. 남은 기간의 목표는 **비공개 재평가에서 기댓값이 가장 높은 이미지를 마지막 유점수 제출로 남기는 것**이다.
- **새 정책(Spirit·FAR·Alpamayo·FLUX)의 학습과 검증은 중단한다.** 일반화를 독립 배치에서 확인할 시간이 없다. 이미 결과가 있는 실험만 기록한다.

**남은 공식 제출 기회.** 12/11 2회(09:00 KST 초기화 기준 1회 사용), 12/12 3회, 12/13 3회다. 접수 뒤 대기열과 채점에 2~5시간 이상 걸린다(오늘 접수 시 대기 28번).

### 실행 항목

- [x] **11:05 연구일지를 ruflo 메모리에 색인했다.** 절 단위로 나눈 237개 항목에 임베딩을 만들고, 공식 손실 원인·인사이트·실행 간 변동·상위권 격차를 의미 검색해 근거 절을 찾았다.
- [x] **11:12 공식 7회 과제별 패널을 만들었다.** 결과는 위 결론과 같다. 분석 요약은 ruflo 메모리 `insight-2026-12-11-official-noise`에도 저장했다. [요약](/home/aiagent/demo_gen/robolab_dec11/official-panel/summary.json)
- [x] **11:14 `10d056bbf52fbf06` 자동 감시를 시작했다.** 20분마다 상태를 조회하고, 채점이 끝나면 과제별 결과를 받아 패널 분석을 다시 실행한다. [감시 기록](/home/aiagent/demo_gen/robolab_dec11/official-panel/watch.log) · [완료 후 분석](/home/aiagent/demo_gen/robolab_dec11/official-panel/analysis-with-shared.txt)
- [x] **13:20 KST 공식 성적으로 판정해 팀 최고 이미지를 최종 후보로 유지했다.** `shared-workers-dec11`은 아래 세 조건 중 종합 하한만 통과했다. 기존 성공 과제 4건을 잃었고 RoboLab 표준은 11.00/50점으로 하한 11.75/50점에 미달했다. 유지한 팀 최고 digest는 `sha256:b679f1d95038036bb4ac474d1c3ff677c55f12b3aaa2259938d13696f4dff53a`다. [공식 과제별 비교](/home/aiagent/demo_gen/robolab_dec11/official-panel/analysis-with-shared.txt)
  1. 종합이 팀 최고 계열 평균에서 1표준편차를 뺀 **40.4% 이상**이다.
  2. 팀 최고 계열이 4회 모두 성공한 과제의 손실이 **2건 이하**다(H1은 4건).
  3. 네 부문 각각 팀 최고 계열 평균보다 **2표준편차 이상 낮지 않다**.
- **대체한 일정** — 17:06 결정으로 12/12 09:30 확인 제출·저녁 재고정과 12/13 예비 재제출을 취소했다. 동일 이미지 재접수도 새 점수로 보드를 바꾼다. 최종 제출 ID와 후속 대기 건만 조회한다.
- [ ] **최종 이미지를 결과 발표까지 보존한다.** Docker Hub 태그·digest, 등록 영수증과 팀 보관본의 위치를 기록하고 최종 제출 이미지의 접근 가능 여부를 확인한다.

## RoboLab 표준 전체 π0.5 후보 · 공식 15회 정책별 재집계 (13:00 KST)

공식 Stage 2 15회의 과제별 결과를 정책별로 나눴다. 순수 π0.5 2회, MolmoAct2 2회, MolmoBot 단독 1회, FLUX 1회, 팀 최고 계열 6회를 포함한다. **RoboLab 표준에서 π0.5는 22.25·22.04점, 팀 최고 계열은 12.0~16.25점**이었다. π0.5의 두 회가 팀 최고 계열의 어느 회보다도 6점 가까이 높았다. 과제별로는 24승 8패이고, 가장 큰 손실은 "Pick up a fruit"(팀 최고 4/4, π0.5 0/2)다. 다른 세 부문은 팀 최고가 같거나 높았다. [정책별 집계](/home/aiagent/demo_gen/robolab_dec11/official-panel/portfolio.py) · [과제별 후보](/home/aiagent/demo_gen/robolab_dec11/official-panel/portfolio-candidates.json)

| 부문 · 평균 원점수 | π0.5 | MolmoAct2 | MolmoBot | 팀 최고 계열 |
|---|---:|---:|---:|---:|
| MolmoSpaces 표준 (50) | 2.5 | 10.5 | 20.0 | 18.67 |
| MolmoSpaces lab (55) | 26.0 | 32.5 | 5.0 | 30.83 |
| RoboLab 표준 (50) | **22.14** | 13.83 | 5.42 | 14.75 |
| RoboLab lab (55) | 25.5 | 24.0 | 10.0 | 24.67 |

공식 lab 첫 관측 13건(MolmoSpaces lab 7, RoboLab lab 6)은 모두 홈 자세가 아닌 같은 자세에서 시작했다. 따라서 홈 자세 분기는 RoboLab 표준만 π0.5로 보낸다. 지시문 목록이 아니라 환경 단위로 나누므로 비공개 재평가의 새 과제에도 같은 규칙이 적용된다. 다른 세 부문을 팀 최고 계열 평균으로 두면 예상 종합은 96.3/210 = **45.9%**(계열 평균 41.8%)다. 통합 이미지 안의 혼합 정밀도 π0.5는 공식 목표 과제 7건에서 평균 0.66점으로 단독 π0.5(약 0.74점)와 비슷했다.

- [x] **후보 이미지 두 개를 빌드했다.** 오늘 제출한 `shared-workers-dec11`에서 `H3_PI05_TWO_TASKS=0`만 바꾼 `full-home-dec11`(`538668e3817a`)과, 여기에 MolmoBot·π0.5 대기열 분리(`H3_SHARE_WORKERS=0`)를 더한 `full-home-ownlock-dec11`이다. [Dockerfile](../../../docker/h3-home-resident/Dockerfile.full-home-ownlock)
- [x] **이미지 안의 분기 코드로 첫 관측 497건을 재생했다.** RoboLab 표준·로컬·비공개 402건은 π0.5, MolmoSpaces 80건·두 lab 15건은 팀 최고 경로로 갔다. [분기 결과](/home/aiagent/demo_gen/robolab_dec11/full-home/route-check.json)
- [x] **12세션 부하 시험을 마쳤다.** 아침 시험의 원본 패킷(`.npz`)과 `positronic/.venv`가 11:05 전후에 삭제돼, 보존된 lab 첫 관측 13건으로 패킷을 다시 만들었다(π0.5 레인은 홈 자세와 RoboLab 지시문). 모든 구성에서 108/108건이 15초 이내였고 경로 불일치·메모리 오류는 0건이었다. [패킷 재구성](/home/aiagent/demo_gen/robolab_dec11/full-home/load/build_packets.py)

| 혼합 12세션 × 3회 중앙값 | 팀 최고 | full-home | full-home-ownlock |
|---|---:|---:|---:|
| MolmoBot | 1.673초 | 2.329초 (+39%) | 1.929초 (+15%) |
| MolmoAct2 | 2.103초 | 1.103초 | 1.645초 |
| π0.5 | – | 1.936초 | 2.430초 |
| 최장 | 3.96초 | 3.54초 | 3.42초 |
| π0.5만 12세션 최장 | – | 3.12초 | 3.15초 |

- [x] **`full-home-ownlock-dec11`을 제출 후보로 선정했다.** 기존 경로의 최대 지연 증가가 +15%로 가장 작고, 두 lab을 처리하는 MolmoAct2는 22% 빨라졌다. 오전에 측정한 팀 최고의 MolmoBot 중앙값은 2.336초여서, 측정마다 팀 최고 자체도 크게 흔들린다.
- [x] **11:43 Docker Hub 등록과 비공개 크레딧 평가 3건 접수(사용자 요청).** 후보를 `docker.io/robertchoi0631/molmoact2-droid-steps5:full-home-ownlock-dec11`(`sha256:0a3d382d74ce50f563ca27a72186dc460ad6b21657e82a097875d4dd481e02e4`)로 등록했다. 바뀐 것은 설정 레이어뿐이며 레지스트리에서 `H3_PI05_TWO_TASKS=0`, `H3_SHARE_WORKERS=0`을 확인했다. 팀 조직 비공개로 `robolab.subset_12` 후보 `7d661372e026d1d1`, `molmo.franka_pick_mini` 후보 `7f28b1f7f7e5d36f`·팀 최고(`b679f1d95038`) `78f547fe45b092a`를 접수했다. 예약은 3.5218크레딧, 가용 잔액은 62.7777크레딧이다. 공식 제출은 0회다. [접수·비교 자료](/home/aiagent/demo_gen/robolab_dec11/full-home/credit-eval/)
- [x] **12:04 RoboLab 전체 120과제 비공개 평가 접수(사용자 승인).** 공식과 같은 `competition.sim_stage_2_v5`는 복합 평가라 비공개 접수가 거절됐고, `robolab.stage_2` 단독은 조직 미승인으로 거절됐다(차감 없음). 대신 `robolab.full_120`에 후보를 접수했다. 제출 ID `67c35714875d9384`, 예약 45.7204크레딧, 접수 후 가용 17.0573크레딧이다. 공식 RoboLab 표준과 이름이 같은 과제는 팀 최고 계열·순수 π0.5 공식 평균과 과제별로 비교한다. [비교 스크립트](/home/aiagent/demo_gen/robolab_dec11/full-home/credit-eval/compare_full120.py)
- [x] **비공개 결과를 판정했다.** `franka_pick_mini`는 양쪽 16/20이었다. `subset_12`는 40.28%로 기존 62.50%를 재현하지 못했다. 이후 `full_120`의 공식 공통 50과제에서 19.41점이 나와 공식 검증을 제안했다. [비교표](/home/aiagent/demo_gen/robolab_dec11/full-home/credit-eval/comparison.txt)
- [x] **15:26 사용자 지시로 공식 1회를 접수했다.** `2ff5d54f53204268`의 결과는 아래에 기록했다.
- [x] **17:06 최종 후보를 선정했다.** RoboLab 표준 20.79점이 기존 최고 16.25점을 넘었고, 다른 세 부문도 계열 평균에서 2표준편차 이상 하락하지 않았다.

## 공식 `10d056` 결과와 최고 이미지 복구 제출 (13:30 KST)

- [x] `10d056bbf52fbf06`(shared-workers-dec11) 종합 41.43%: MolmoSpaces 표준 22/50, lab 29/55, RoboLab 표준 11/50, lab 25/55. 팀 모델이 4회 모두 성공한 과제 중 4개를 잃어 기준 ②에 불합격했고, RoboLab 표준은 팀 모델 평균보다 약 2SD 낮아 기준 ③이 경계선이다. 최종 후보에서 뺐다.
- [x] 비공개 결과: pick_mini는 후보와 팀 최고 모두 16/20. subset_12에서 후보는 40.3%로, 12/5 순수 π0.5의 62.5%에 못 미쳤다(과제당 1회, 120과제 평가와 컨테이너를 같이 썼을 가능성).
- [x] 사용자 승인 후 팀 최고 이미지 `sha256:b679f1d9…`를 공식 복구 제출했다. 제출 ID `ea61dbca5ba54`, 오늘 남은 횟수는 1회다.
- [x] **15:00 KST 팀 최고 이미지 복구 제출 `ea61dbca5ba54`의 채점 완료를 확인했다.** 210회 종합 42.86%로 같은 이미지의 팀 최고 기록 43.33%보다 원점수 1점 낮았다. [공식 결과](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=ea61dbca5ba54)
- [x] **15:26 KST 후보 공식 제출(사용자 지시 "지금 제출해").** `full-home-ownlock-dec11`(`sha256:0a3d382d74ce50f563ca27a72186dc460ad6b21657e82a097875d4dd481e02e4`), ID `2ff5d54f53204268`, 키 `official-dec11-full-home-ownlock-0a3d382d`. 12/11 UTC 공식 제출은 `10d056`·`ea61`·`2ff5` 3회로 남은 횟수는 1회다. 12일 아침 [12월 8일 공식 공지](https://competition.phail.ai/updates)에서 하루 4회, 09:00 KST 갱신을 확인했다.
- [x] **17:06 `2ff5d54f53204268` 공식 47.52%(24/31/20.79/24), 팀 최고 경신.** 기준 ①②③ 모두 통과해 **최종 이미지로 결정**했다. 이후 실험 제출을 하면 마감 전에 이 이미지를 다시 제출해 마지막 채점 제출로 남긴다.
- [x] 비공개 full_120(`67c35714875d9384`) 32.67%. 공식과 겹치는 50과제 합은 후보 19.41, 팀 계열 14.72, 순수 π0.5 22.14였다. 당시 예상 종합은 약 44.6%였고 15:26 공식 접수로 검증했다.

## 후보 안 π0.5 품질 회복 · 순수 π0.5 수준 접근 (15:30 KST, 사용자 지시)

**배경.** 공식 RoboLab 표준과 겹치는 50과제 합은 순수 π0.5 22.14(공식 2회), 후보 19.41(비공개 1회)이다. 원인 후보는 셋이다. ① 혼합 4/8비트 양자화(12/11 Y1에서 혼합은 첫 접근이 27.5cm 빗나갔고 BF16은 3.6cm), ② 동시 세션 대기에 따른 지연(단독 0.26초, 12세션 부하 1.7~2.4초), ③ 1회 측정의 잡음(팀 계열 회차 SD 1.9). BF16 전체 상주는 기존 두 모델(약 19.5GiB)과 함께 올리면 메모리 부족이다.

- [x] 1. 메모리 예산: 후보 이미지에서 π0.5 상주 바이트와 GPU 전체 사용량을 실측한다. W8 전체(4비트 제거) 변형의 상주량을 계산하고 24GiB 안에 들어가는지 확인한다.
  - 15:20 결과: π0.5 가중치 상주량은 2.26GB다. 4비트 텐서 3개(임베딩 527M, MLP gating 1,208M, MLP linear 604M 파라미터)가 2.34G 파라미터이고, 8비트가 1.01G다. A5000 12세션 부하 중 GPU 최대 사용량은 팀 최고 21,060MiB, 후보 23,485MiB이며 총용량은 24,564MiB다(여유 약 1,079MiB). 전체 W8로 바꾸면 +1.17GB가 필요해 **여유를 초과**한다. 정밀도 손실을 만드는 MLP 두 텐서만 8비트로 올려도 +0.91GB라 여유가 약 170MiB만 남는다. 공식 환경은 24GB MIG 조각이라 A5000보다 여유가 작거나 같을 수 있다. 메모리 부족이 한 번 나면 제출 전체가 무효가 되므로 **2~4단계는 중단**한다.
  - 임베딩만 8비트로 올리는 변형(+0.26GB)은 메모리에 들어가지만, 임베딩은 토큰 조회에만 쓰여 품질 효과 근거가 없어 진행하지 않는다.
- **2~4단계 중단 · 미실행.** W8 빌드, BF16 대비 관절·그리퍼 대조, W8의 혼합·π0.5 전용 부하 검증은 메모리 검토에서 제외했다.
- **5단계 보류 · 미실행.** π0.5 디노이즈 스텝은 기본 10을 유지한다. 지연 단축이 최종 점수를 올린다는 근거가 부족하다.
- [x] 6. 판정: 정밀도 회복은 메모리 제약으로 불가하다. 후보 `full-home-ownlock-dec11`을 그대로 유지한다. (원안: 1~4를 통과하면 W8 후보를 후보 `full-home-ownlock-dec11`의 대안으로 올린다. 등록·비공개·공식 접수는 각각 승인을 받는다.)

## 마감과 인계

<!-- daily-plan:closed -->

12일 아침에 11일 결과를 대조했다. 인계 표시를 제외한 체크리스트는 완료 30개, 미완료 1개다. 최종 이미지 보존을 12일에 넘겼다. 23:05까지 진행한 MolmoBot 플로우 5는 짝 비교 84회에서 29→26회 성공해 제외했다. [연구일지](../../JOURNAL.md#2026-12-11-연구-마감)

<!-- daily-plan:next -->
[다음 날 액션플랜](2026-12-12-daily-actions.md)
