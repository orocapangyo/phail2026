# 12월 10일(목) 액션플랜

**검증 순서**는 **H1 → H2 → H3**다. H1은 노란 블록 쌓기와 큐브·블록 통 정리에 π0.5를 추가한 이미지(`d2f7212aa619`), H2는 아홉 과제에 π0.5를 적용한 이미지(`8777d183968f`), H3는 클대리 제안 2의 홈 자세 분기·세 모델 상주 후보다. 12월 10일 01:28 KST에 팀 최고 원본과의 직접 비교를 마친 H1 한 건을 공식 접수했다. 제출 ID는 `5dbefed43aefb5`이며 04:10 확인 기준 210회 채점 완료, 공식 38.51%(27위)다. H2는 가능한 로컬 검증을 마쳤으며 H2와 팀 최고의 두 lab 완주 비교는 미측정이다. H2는 12:58 로컬 검증 후 제출을 보류했다. H3 이미지를 빌드해 로컬 G1~G3을 통과했다. G4에서 팀 최고 3/5점, H3 2/5점으로 비공개·공식 제출을 보류했다. 공식 비교 기준은 팀 최고 43.33%(제출 `7779620e87e38fda`), 같은 이미지의 재제출은 41.78%다. [팀 최고 성적](../../stage2-7779620e87e38fda.md) · [전일 마감 기록](2026-12-09-daily-actions.md)

## 1순위 · H1 노란 블록 쌓기와 큐브·블록 통 정리

<!-- daily-plan:imported -->

<!-- research:dec10-open -->

- [x] **노란 블록 두 번째 신규 배치(Y2).** 시드 242359447에서 팀 최고 `1ab56721`·지연 수정본 `9da8fdaf`·H1 `d2f7212a`의 초기 상태·최종 점수·실제 분기를 대조했다. Y2 점수는 각각 0·0·1점이었다. 지연 수정본은 12월 9일 23:58, H1은 12월 10일 00:02, 팀 최고는 00:06에 채점됐다. 전날 Y1을 포함한 각 모델 합계는 0/2·0/2·2/2점이다. [배치별 세 모델 원본](/home/aiagent/demo_gen/robolab_dec09/expanded-stack-triples-rivYO4ye/combined-results.json)
- [x] **H1의 로컬 제출 이미지 패키지를 재검증했다.** 매니페스트 `sha256:4784a9339eb61c5d3e408352f3f7fe76d5c1f133100273be8dc384911a71a4a8`의 49개 레이어 중 43개는 기존 베이스와 공유한다. 로컬 변경 레이어 6개의 압축·해제 해시를 대조했다. [이미지 검증 기록](/home/aiagent/demo_gen/robolab_dec09/fair3-yellow-bin-default-tve_cf0d/oci-reverified-dec10.json) 00:24:42에 같은 매니페스트를 Docker Hub에 등록했다. 태그·digest로 읽은 바이트와 49개 레이어를 공개 조회로 검증했다. 00:25:32부터 단일 공식 접수 작업이 팀 최고와의 직접 비교를 기다리고 있다. [등록 영수증](/home/aiagent/demo_gen/robolab_dec10/h1-official-4784a933/registry-receipt.json) · [접수 대기 상태](/home/aiagent/demo_gen/robolab_dec10/h1-official-4784a933/dispatch-state.json) <!-- h1-publication-dec10 -->
- [x] **큐브·블록 통 정리 두 배치를 비교한다.** C1·C2에서 팀 최고 원본과 H1을 같은 초기 상태로 총 4회 실행한다. C1은 팀 최고부터, C2는 H1부터 시작한다. 노란 블록과 별도로 통 안에 들어간 물체 기준의 원점수와 새로 잃은 점수를 배치별로 기록한다. 과거 실행은 회당 608~813초였으므로 두 배치의 네 실행은 합계 약 41~54분으로 예상한다. 이 시간에는 이후의 우유팩·혼합 부하 검증이 포함되지 않는다. [시드·실행 순서·실측 소요시간](/home/aiagent/demo_gen/robolab_dec09/expanded-stack-triples-rivYO4ye/manifest.json)
- [x] **기존 성공과 제출 조건을 확인한다.** 우유팩을 놓쳤던 배치(시드 119683074)에서 후보의 주스·우유 투입과 최종 완주를 대조한다. 분기를 바꾸지 않은 인접 블록 과제와 24GB 혼합 응답은 후보 이미지에 적용되는 증거를 확인한다. 팀 최고 대비 득실과 이전 종이팩 후보의 성공 보존 여부, 지연, 검증한 이미지 digest를 함께 기록해 제출 권고 또는 보류를 결정한다. [기존 종이팩 결과](/home/aiagent/demo_gen/robolab_dec09/molmo-mixed-queue-_ck7w0z7/carton-postmortem.json) · [H1 이미지](/home/aiagent/demo_gen/robolab_dec09/fair3-yellow-bin-default-tve_cf0d/image-receipt.json) 01:28:24에 H1 기술 검증 6개를 통과했다. 종이팩 1점, MolmoSpaces 4/5점, 기존 부하 44/44건과 별도 혼합 36/36건이 15초 이내였다. [최종 검증](/home/aiagent/demo_gen/robolab_dec09/d2-qualification-IzxKgM3b/decision.json)

## 2순위 · H2 아홉 과제 π0.5 분기

- [x] **H2 완료 · 공식 제출 보류.** 로컬 세 배치에서 팀 최고 모델과 1/3점으로 동률이었다.

H1은 두 lab에서 성공 13건을 잃고 4건을 얻었다. H2 검증에는 같은 과제에서 팀 최고 모델의 기존 성공이 유지되는지 확인하는 절차를 추가했다. H2는 12월 9일 23:33에 빌드한 이미지 `8777d183968f`다. [H1 공식 점수 분석](../../JOURNAL.md#0722-kst--h1의-목표-과제는-개선됐는데-공식-종합-점수가-하락한-이유)

- [x] **공식 lab 비교 대상 110건을 고정했다.** 두 lab에서 각각 55개 과제를 팀 최고 원본·같은 이미지 재제출·H1 간에 맞췄다. H1이 잃은 13건 중 팀 최고가 두 번 모두 성공한 6건을 우선 확인한다. 나머지 손실 7건, 새 성공 4건과 양쪽의 결과가 같았던 93건도 표에 포함했다. [과제별 공식 대조표](/home/aiagent/demo_gen/robolab_dec10/h2-h1-lab-review/official-lab-reference.json)
- [x] **저장된 lab 지시문 110개에서 실제 이미지의 정책 선택을 비교했다.** 팀 최고와 H2 모두 MolmoSpaces 55/55개, RoboLab 55/55개에서 MolmoAct2를 골랐다. [이미지별 분기 결과](/home/aiagent/demo_gen/robolab_dec10/h2-h1-lab-review/archived-lab-routes.json)
- [x] **손실 13건을 H2 빌드 테스트에 추가했다.** 공식 H1 리플레이의 실제 지시문 13개에서 요청 접수와 추론 시점 모두 팀 최고와 같은 MolmoAct2를 고르는지 검사한다. 고정 H2 이미지에서 기존 항목을 포함한 테스트 4개가 모두 통과했다. [H2 분기 테스트](../../../docker/fair3-pi05-defaults/test_routes.py) · [리플레이 입력 기록](/home/aiagent/demo_gen/robolab_dec10/h2-h1-lab-review/h2-routes-inputs.json)
- [x] **H1의 손실 13건에서 첫 행동 시퀀스를 대조했다.** H1 공식 리플레이의 첫 영상·관절·그리퍼 상태·지시문을 복원해 팀 최고와 H2에 같은 입력을 주었다. 난수를 맞춘 13장면 × 3회에서 15스텝 전체가 **39/39 일치**했고, 관절·그리퍼 최대 차이는 0이었다. 난수를 고정하지 않은 별도 시험에서도 두 이미지가 각각 39/39회 응답했다. [실측 결과](/home/aiagent/demo_gen/robolab_dec10/h2-h1-lab-review/h2-routes-action-results.json)
- [x] **우선 6과제에서 동작이 갈라지기 직전과 물체 접촉 단계의 후속 행동을 대조했다.** 공식 H1과 팀 최고 원본의 기록에서 첫 지속 차이는 첫 명령 후 1.87~7.47초에 나타났다. 양쪽 궤적에서 복원한 관측 22개 × 난수 시드 3개를 팀 최고와 H2에 재생했을 때 66/66쌍의 15스텝 행동이 전부 일치했다. 최대 차이는 관절 0 rad, 그리퍼 0이었다. [후속 행동과 응답 시간](/home/aiagent/demo_gen/robolab_dec10/h2-followup-six/summary.json) · [공식 궤적의 분기 시점](/home/aiagent/demo_gen/robolab_dec10/h2-followup-six/divergence-and-inputs.json)
- [x] **두 lab 완주 비교는 미측정으로 종결했다.** MolmoSpaces의 DROID 장면 팩과 RoboLab의 lab 과제 클래스가 이 호스트에 없어 H2의 완주·회복 건수와 210회 종합 점수는 미측정이다. 현재 제출 판단에서는 이 110회의 순이득을 전제하지 않는다. [설치 자산 점검](/home/aiagent/demo_gen/robolab_dec10/h2-h1-lab-review/h2-routes-action-results.json) · [점수 계산 조건](/home/aiagent/demo_gen/robolab_dec10/h2-h1-lab-review/score-scenarios.json)

- [x] **주황색 계량컵 두 배치와 기존 과일 집기 한 배치를 채점했다.** OR1(417910946)·OR2(11217698)에서 팀 최고와 H2 모두 0/2점이었다. H2는 π0.5로 컵을 두 번 잡았으나 5cm 들기 기준에 미달했다. 과일 집기 NG(530931843)는 두 모델 모두 1점으로, H2의 기존 MolmoAct2 분기와 성공을 확인했다. 세 배치 합계는 각각 1/3점이다. [배치별 점수](/home/aiagent/demo_gen/robolab_dec09/robolab-expert-portfolio-HrgpdJjR/orange-pairs/combined-results.json) · [과일 집기 분기·원점수](/home/aiagent/demo_gen/robolab_dec09/robolab-expert-portfolio-HrgpdJjR/orange-pairs/NG-receipt.json)
- [x] **12세션 혼합 부하를 통과했다.** 지연 수정본(Fair3)과 H2에 같은 36개 입력을 주었다. 각 이미지가 예정된 경로에서 36/36회 유효한 행동을 15초 안에 반환했다. 왕복 응답 시간 중앙값·최장은 지연 수정본 2.41·8.83초, H2 3.23·6.58초였다. [요청별 대조](/home/aiagent/demo_gen/robolab_dec10/h2-mixed-load/verified-pair.json)

## 3순위 · H3 홈 자세 분기와 세 모델 상주

- [x] **H3 완료 · 비공개 평가와 공식 제출 보류.** G1~G3을 통과했고 G4 다섯 장면에서 팀 최고 3/5점, H3 2/5점을 기록했다.

H3는 팀 최고 MolmoBot·MolmoAct2와 홈 자세용 π0.5를 24GB GPU 한 장에 상주시킨 후보다. 12월 10일 로컬 검증에서 다섯 장면 중 국자 놓기 한 장면이 팀 최고보다 낮았다. 제안서의 46.9%는 부문별 점수를 가정한 계산값이며, H3의 공식 채점 결과는 없다. [클대리 제안 2](../../클대리제안-2026-12-09.md)

### 구현과 팀 최고 재현

- [x] **24GB 단일 GPU에 세 정책을 상주시켰다.** RTX A5000에서 기존 두 모델 워밍업 후 MolmoBot 9,122MiB, MolmoAct2 10,704MiB였다. π0.5 BF16은 세 모델 기동 중 메모리 부족으로 실패했고, π0.5 가중치 24개를 그룹 단위 4·8비트로 줄인 후보는 세 정책을 번갈아 호출했다. 직렬 재생에서 보드 전체 최고 23,568MiB를 기록했다. [메모리 측정](/home/aiagent/demo_gen/robolab_dec10/h3/memory/summary.json)
- [x] **H3 이미지를 로컬에 빌드했다.** 팀 최고 레이어 38개를 보존했다. 첫 관측의 7축 `robot_state.q`가 홈 자세 `[0, −0.628, 0, −2.513, 0, 1.885, 0]`의 각 축에서 0.02 rad 이내이면 π0.5를 세션 끝까지 사용한다. 그 밖에는 팀 최고 분기를 따른다. 로컬 매니페스트 `sha256:d317dc50b0d889bd212d60486e62c0a4dd5e536dd1f5f9174b52ed8e520fd318`. [빌드 코드](../../../docker/h3-home-resident/build.sh) · [이미지 검증](/home/aiagent/demo_gen/robolab_dec10/h3/images/mixed-dec10/receipt.json)
- [x] **G1 · 첫 관측 분기.** 13:28 KST에 실제 세션 분기 함수로 초기 관측 파일 484개를 재생했다. 내용이 고유한 파일은 482개였다. π0.5 402건, MolmoBot 68건, MolmoAct2 14건으로 첫 선택·세션 중 고정·세션 종료 후 재사용 모두 오류 0건이었다. 실측 자세 6종을 포함한 단위 시험도 통과했다. [입력과 검증 결과](/home/aiagent/demo_gen/robolab_dec10/h3/g1/summary.json)
- [x] **G2 · 기존 두 모델의 행동이 일치했다.** 팀 최고와 같은 관측·난수에서 MolmoBot 15/15건, MolmoAct2 12/12건의 분기와 그리퍼를 포함한 전체 행동 묶음이 바이트 단위로 일치했다. [원본 대조](/home/aiagent/demo_gen/robolab_dec10/h3/qualification/g2-mixed-verdict.json)

### 혼합 부하와 로봇 평가

- [x] **G3 · 24GB 한 장에서 12개 세션을 동시에 처리했다.** π0.5 3개와 기존 경로 9개를 3라운드 호출해 매회 12/12건 성공, 총 36/36건을 15초 안에 반환했다. 가중치 교체 0회, 최장 4.14초였다. 경로별 중앙값은 팀 최고→H3 순으로 MolmoBot 3.35→2.77초, MolmoAct2 2.58→1.99초였다. [요청별 부하 비교](/home/aiagent/demo_gen/robolab_dec10/h3/qualification/g3-mixed-verdict.json)
- [x] **G4 · 다섯 장면 비교 완료, 팀 최고 성적 보존 기준 미통과.** 같은 초기 물리 상태·카메라 순서·지연 조건에서 팀 최고 3/5점, H3 2/5점. #79·#0·#276·#733은 각각 0·0·1·1점으로 같았고, 국자를 그릇에 놓는 #802에서 1→0점이었다. #733·#802에는 같은 부문의 다른 장면에서 측정한 공식 지연을 두 모델에 똑같이 적용했다. [장면별 비교](/home/aiagent/demo_gen/robolab_dec10/h3/g4/h3-3abd7cd2c144/comparison.json)
- [x] **#802를 역순으로 한 번 더 비교했다.** H3를 먼저, 팀 최고를 다음으로 실행해 둘 다 1점을 받았다. 두 번을 합치면 팀 최고 2/2, H3 1/2 성공이다. 첫 다섯 장면 비교의 G4 미통과 판정을 유지한다. [반복 비교](/home/aiagent/demo_gen/robolab_dec10/h3/g4/802-repeat/analysis.json)
- [x] **G5 · 비공개 RoboLab 12과제 미실행으로 종결했다.** G4 미통과로 `robolab.subset_12` 접수를 보류했다. 계획한 평가 1회(예상 약 2.4크레딧)의 실제 사용액은 0크레딧이다. 목표였던 π0.5 선택 12/12와 평균 52.50% 이상(π0.5 단독 62.50%에서 허용 하락 10%p)은 이 비공개 평가에서 측정하지 않았다. [12과제 기준 성적](../../robolab-subset12-2026-12-05.md)
- [x] **8초 대기·가중치 교체 방식을 비교했다.** 기존 모델 우선 방식도 G2에서 27/27건이 일치했지만, G3에서 π0.5 요청 4건이 대기시간을 초과했다. 혼합 부하 32/36건 성공, 가중치 상태 전환 10회, MolmoAct2 중앙값 5.06초로 기준 미달이다. 후속 장면 검증은 세 정책 상주 이미지로 진행한다. [대안 부하 결과](/home/aiagent/demo_gen/robolab_dec10/h3/qualification/g3-priority8-verdict.json)

## 팀 최고 원본 개선 후보 · Stable12와 Open12

- [x] **후보와 비교 기준 고정.** 공식 43.33% 팀 최고 원본을 부모로 사용한다. MolmoBot이 예측한 12스텝의 그리퍼 상태가 일정할 때 반환 행동 수를 최대 8개에서 12개로 늘리고, 기존 방출 처리를 보존한다. 이전의 다른 부모 이미지에서 같은 방식이 카드 놓기를 0→1점으로 개선했다. [선행 실험](/home/aiagent/demo_gen/robolab_dec09/molmo-successor-5s98le0w/closed-loop-comparison.json)
- [x] **원본 레이어를 확인하고 빌드했다.** 팀 최고 레이어 38개에 MolmoBot 워커 한 파일만 변경한 레이어 1개를 추가했다. 로컬 매니페스트는 `sha256:9ee0486a0ee7e37bb9281178e868d3aaa60f378fa26ff92a9ac8dee751b07d34`다. [빌드 스크립트](../../../docker/team-best-horizon/build.sh) · [레이어와 코드 검증](/home/aiagent/demo_gen/robolab_dec10/best-horizon/receipt.json)
- [x] **실제 행동과 응답시간 확인.** 동일 관측 15건에서 팀 최고가 내보낸 전체 행동이 Stable12 출력의 앞부분과 모두 바이트 단위로 일치했고, 12건에서는 행동이 연장됐다. 혼합 12세션 3라운드의 36/36건이 15초 안에 응답했다. 중앙값 3.02초, 최장 5.78초. [원시 응답 비교](/home/aiagent/demo_gen/robolab_dec10/best-horizon/checks/live.json)
- [x] **기존 다섯 장면에서 팀 최고 성적을 비교했다.** 팀 최고 3/5점, Stable12 4/5점. 카드 놓기 0→1점, 국자 놓기·숟가락 집기·국자 집기 각 1→1점, 머그잔 놓기 0→0점이었다. [장면별 점수](/home/aiagent/demo_gen/robolab_dec10/best-horizon/eval/comparison.json)
- [x] **추가 세 장면과 카드 재시험 완료.** 감자 놓기와 컵 집기는 모두 0점, 칼 놓기는 팀 최고 1→Stable12 0점이었다. 8장면 합계는 양쪽 4/8점이다. 카드 놓기 반복은 팀 최고 0/2, Stable12 2/2 성공이었다. [추가 3장면 비교](/home/aiagent/demo_gen/robolab_dec10/best-horizon/holdout/paired-results.json) · [카드 역순 비교](/home/aiagent/demo_gen/robolab_dec10/best-horizon/eval/repeat-comparison.json)
- [x] **Open12의 접근·운반 제어를 검증했다.** 기존 다섯 장면 4/5점, 추가 세 장면 0/3점. 칼 놓기는 팀 최고·Stable12 각 1/2회, Open12 0/2회였다. 12세션 36/36건 응답, 최장 5.54초였다. [칼 놓기 반복](/home/aiagent/demo_gen/robolab_dec10/best-horizon-open/holdout/knife-repeat/comparison.json) · [이미지](/home/aiagent/demo_gen/robolab_dec10/best-horizon-open/receipt.json)
- [x] **개발에 사용하지 않은 두 배치와 최종 후보 비교.** 포크 놓기 #857은 모두 0점, 숟가락 집기 #762는 모두 1점이었다. 숟가락 집기에서 팀 최고→Stable12 성공 시각은 20.00→18.74초, 호출은 10→8회였다. 첫 실행 기준 10개 장면 총점은 세 모델 모두 5/10이다. 카드 놓기 팀 최고 0/2회→Stable12 2/2회, 칼 놓기 반복 성적을 근거로 **후속 후보 1순위는 Stable12**로 기록한다. 전체 성공률 상승은 확인되지 않았으며 비공개·공식 접수는 0건이다. [후보 종합 대조](/home/aiagent/demo_gen/robolab_dec10/best-horizon/verified-comparison.json) · [새 두 장면](/home/aiagent/demo_gen/robolab_dec10/best-horizon-open/holdout/external-stable12/paired-results.json)

- [x] **Stable12 제출 파일 준비.** 팀 최고 이미지의 레이어 38개를 레지스트리에서 확인했다. 신규 레이어·설정·매니페스트 합계는 28,122바이트다. 공식 1회 접수에 사용할 이미지 식별자와 거래 키를 고정했다. 20:20 기준 Stable12는 로컬에만 있고, 공식 목록에서 오늘 09:00 이후 접수는 0건이었다. [제출 파일과 절차](/home/aiagent/demo_gen/robolab_dec10/best-horizon/stable12-submission-readiness.json) · [공식 목록 조회](/home/aiagent/demo_gen/robolab_dec10/best-horizon/official-list-before-stable12.json)
- [x] **20:31 Stable12 추가 비교 완료 · 공식 제출 보류 권고.** 서로 다른 집에서 미리 고른 네 장면의 첫 실행은 팀 최고 2/4점, Stable12 1/4점이었다. 기존 열 장면까지 합치면 팀 최고 7/14점, Stable12 6/14점이다. 감자 놓기 한 배치(#637)에서 팀 최고만 성공했다. 제출 파일은 준비됐으며 이미지는 로컬에 보관했다. [추가 비교 조건](/home/aiagent/demo_gen/robolab_dec10/best-horizon-evening-fresh4/prereg.json) · [네 장면 결과](/home/aiagent/demo_gen/robolab_dec10/best-horizon-evening-fresh4/paired-results.json)

## 후속 제출 후보 · 운반 중 미끄러짐 대응

팀 최고 원본(공식 43.33%)에서 시작한다. 국자 놓기 #802의 실패 회차는 처음 잡은 뒤 접촉을 잃었고, 감자 놓기 #637에서는 Stable12가 그릇에 늦게 도달했다. 두 장면은 개발과 원인 분석에 사용한다. [국자 접촉 기록](/home/aiagent/demo_gen/robolab_dec10/h3/g4/802-diagnosis.json) · [감자 운반 기록](/home/aiagent/demo_gen/robolab_dec10/best-horizon-evening-fresh4/trajectory-audit.json)

- [x] **정책 입력에서 접촉 손실 단서를 점검했다.** 국자·감자 6회와 별도 개발 궤적 46회에서 기록된 명령을 그대로 재생했다. Contact4 조건은 충분히 이른 손실 경고 0회, 오경보 3회였다. Stable12의 닫힘 명령 12개를 같은 관측에서 원본이 반환했을 8개로 환산해도 감자 #637의 경고는 행동을 바꾸기에 늦었다. 손목 영상의 위치 기준도 별도 개발 궤적에서 제때 포착한 손실 0건에 오경보 12건이었다. 새 6개 장면은 이 집계에서 제외했다. [정확한 발동 조건 대조](/home/aiagent/demo_gen/robolab_dec10/slip-detection-evening/contact4-guard-scores.json) · [같은 관측에서의 환산](/home/aiagent/demo_gen/robolab_dec10/slip-detection-evening/contact4-same-state-projection.json)
- [x] **Contact4 로컬 이미지와 제출 파일을 준비했다.** 팀 최고 원본에서 출발해, 연속으로 닫힘 명령을 예측하는 동안 그리퍼가 더 닫히고 팔 관절도 움직였을 때 반환하는 행동을 8개에서 4개로 줄인다. 방출 명령과 세션 간 상태 분리를 포함한 CPU 검사 5건을 통과했다. 20:45 레지스트리에서 부모 레이어 38개를 확인했다. 등록할 파일은 27,583바이트이며 로컬 매니페스트는 `sha256:b872f0d38856ca36fddfb5d1bbbdba231d74f0a9344bd4d37e34264e1f43121a`다. 실제 발동과 성능은 아래 장면 비교에서 확인한다. [구현](../../../docker/team-best-horizon/contact4/hybrid.py) · [등록 전 확인](/home/aiagent/demo_gen/robolab_dec10/slip-candidate-qualification/registry-b872f0d38856-check.json)
- [x] **21:06 새 여섯 장면 비교 완료 · Contact4 공식 제출 보류.** 20:41에 고정한 집기 3개와 놓기 3개에서 팀 최고 4/6점, Contact4 3/6점을 기록했다. 세 장면은 원본부터, 세 장면은 후보부터 실행했다. 새 성공은 0건이고 병 집기 #250에서 원본의 성공 1건을 잃었다. 변경된 조건은 뒤집개 놓기 #981에서만 한 번 작동했고 두 모델 모두 0점이었다. 12세션 혼합 부하 시험은 36/36건이 15초 이내(최장 5.33초)였다. 제출 기준 중 새 장면 순이득을 충족하지 못했다. 개발용 #802·#637은 별도 집계한다. [사전 선정과 실행 순서](/home/aiagent/demo_gen/robolab_dec10/team-best-evening-successor-fresh6/prereg.json) · [결과](/home/aiagent/demo_gen/robolab_dec10/team-best-evening-successor-fresh6/paired-results.json) · [부하 실측](/home/aiagent/demo_gen/robolab_dec10/slip-candidate-qualification/mixed-070d728c537e.json)
- [ ] **π0.5 정밀도의 영향은 별도로 측정한다.** 같은 RoboLab 배치에서 BF16 원본과 4·8비트 혼합 정밀도 후보의 과제별 완주율을 비교한다. 배치·시드·행동 설정을 맞추고 정밀도별 점수와 지연을 기록한다.

## 승인과 제출 일정 · 서울 시각

- [x] **H1의 공식 제출 1회 승인.** 12월 10일 사용자가 직접 비교 뒤 준비되면 제출하도록 승인했다. 노란 블록·큐브 통 정리의 팀 최고 대비 득실, 기존 과제 점수와 시간 제한을 확인하고 준비된 H1 매니페스트 `sha256:4784a9339eb61c5d3e408352f3f7fe76d5c1f133100273be8dc384911a71a4a8`를 고정해 공식 1회를 접수한다. 한 거래 키로 접수 ID와 공식 목록을 대조한다. H3는 두 후보의 판정 뒤 G1~G5 실측을 모두 통과한 경우 승인 대상으로 올린다. 공식·비공개 및 신규·복구 제출은 **각 건별로 후보명·digest·목적·횟수 또는 비용을 알리고 사용자 승인 후** 접수한다. 22:00은 복구 이미지의 별도 승인 검토 시각이다. 하루 공식 한도는 4회이고 서울 09:00에 초기화된다. [팀 제출 절차](../../SETUP.md#7-제출) · [대회 공지](https://competition.phail.ai/updates) 01:28:36 KST 접수 완료. 제출 ID `5dbefed43aefb5`, 접수 당시 `pending`. [제출 영수증](/home/aiagent/demo_gen/robolab_dec10/h1-official-4784a933/official-receipt.json) · [공식 목록](/home/aiagent/demo_gen/robolab_dec10/h1-official-4784a933/official-list-verification.json)
- **12/11**에는 H3가 공식 채점을 받은 경우 H3의 공식 MolmoSpaces 두 부문 합계가 50점 이상, RoboLab 표준이 18점 이상인지 확인한다. 둘 다 충족하면 동일 digest 재제출 1회의 승인을 요청해 반복 성적을 확인한다.
- **12/12**에는 H3 두 회 평균이 팀 최고 이미지 두 회 평균(원점수 약 89.4/210)을 넘으면 H3를, 그 밖에는 팀 최고 digest를 최종 후보로 정한다. **12/13**에는 새 실험을 멈추고 마지막 유점수 제출의 digest를 확인한다. 필요하면 해당 후보의 확인 제출 승인을 요청한다. 최종 마감은 **12/14 08:59 KST**다. [최종 제출 선정 공지](https://competition.phail.ai/updates)

## 앞선 지연 수정본의 검증 기록

- [x] **기존 지연 수정본의 동시 부하와 점수를 확인했다.** 12월 9일 다섯 장면에서 선행 후보 점수를 유지했고 2차 혼합 부하는 36/36건이 15초 이내였다. 종이팩 양성 배치는 1→0점이었다. 이 실험은 H3의 G3·G4와 별도로 기록한다. [점수·부하 종합](/home/aiagent/demo_gen/robolab_dec09/molmo-mixed-queue-_ck7w0z7/summary.json)

## 병렬 연구 · Alpamayo 후속 학습

- [x] **그리퍼 열기 동작을 다시 학습했다.** 어제의 행동 모델을 시작점으로 열기 동작의 학습 비중을 높인 후보와 대조군을 CPU에서 각각 220회 갱신했다. 검증 자료에서는 후보가 5/15회, 대조군이 1/15회 올바른 방향으로 열었다. 시험 자료에서는 둘 다 0/28회였다. [학습·평가 결과](/home/aiagent/demo_gen/robolab_dec10/alpamayo-parallel-head/metrics.json)
- [x] **세 카메라의 공간 특징으로 네 스텝의 행동을 예측하는 두 모델을 비교했다.** 같은 자료로 어텐션과 MLP를 각각 528회 갱신했다. 시험 자료의 접근 구간 관절 오차는 어텐션 0.01221 rad, MLP 0.01192 rad였고 그리퍼 열기는 모두 0/28회였다. 두 새 후보 모두 제출 근거가 될 개선을 보이지 않았다. [비교 결과](/home/aiagent/demo_gen/robolab_dec10/alpamayo-far-head/offline-results.json)
- [x] **기존 학습 영상에서 빠진 열기 관측을 찾아 추가했다.** 완주 시연에서 아직 학습하지 않은 관측 2개와 뒤따르는 행동 8개를 복원했다. 기존 관측을 같은 수만큼 반복한 대조군과 추가 학습한 결과, 시험 자료의 열기 방향은 양쪽 모두 0/28회였다. [입력과 학습 결과](/home/aiagent/demo_gen/robolab_dec10/alpamayo-release-anchors/results.json)
- [x] **13:02 새 학습 배치 2개에서 시연 수집 및 후속 학습을 마쳤다.** 교사 개입 후 두 배치에서 바나나를 들어 옮겼고, 한 배치에서 그릇에 놓았다. 성공 시연의 관측 31개와 명령 124개를 추가해 학습했지만 시험 자료의 그리퍼 열기는 대조군·후보 모두 0/28회였다. 후보 채택을 보류하고 GPU를 반환했다. [시연 검증](/home/aiagent/demo_gen/robolab_dec10/alpamayo-fresh-release/collection-results.json) · [시험 결과](/home/aiagent/demo_gen/robolab_dec10/alpamayo-fresh-release/results.json)

## 보류한 연구와 재개 조건

| 작업 | 이번 계획에서의 처리 |
|---|---|
| 우유팩 운반 교정·신규 4배치, 바나나 등 π0.5 교정 시연 학습 | 과제별 교정은 보류하고 시드·성공 및 실패 궤적·채택 기준을 보존한다. |
| MolmoSpaces 다장면 실패 진단, Droid Mini, 월드모델 | H3에서는 G4의 다섯 장면을 먼저 비교한다. 나머지 실패 장면과 월드모델 실험은 후속 연구로 이월한다. |
| Spirit·다층 영상 특징을 사용하는 FAR 학습 | 기존 평가와 미실행 설계를 보존한다. Alpamayo의 단일 층 영상 특징을 이용한 별도 실험은 위 병렬 연구에 기록했다. |
| FLUX V2와 MolmoBot 행동 길이 12 | 혼합 부하 6/12건만 15초 이내였던 FLUX V2는 이번 제출에서 제외한다. 행동 길이 12는 H3의 공식 성적을 확인한 뒤 한 가지만 바꾼 후속 모델로 비교한다. |

이월한 장면·시드와 이전 실험 설계는 전일 체크리스트에 있다. [12월 9일 액션플랜](2026-12-09-daily-actions.md)

## 서버 자원과 마감

- [ ] **서버 자원 확보.** 남은 평가에 쓸 GPU·호스트 RAM·디스크를 확인하고, 재부팅 전에 FLUX V2 신규 레이어 3개의 보존 위치를 확보한다.
- [x] **23:00 연구 마감.** 후보별 이미지와 점수, 제출 판단, 확인된 크레딧 사용량과 서버 자원을 [연구일지](../../JOURNAL.md#12월-10일-2300-kst-연구-마감)에 기록했다. π0.5 정밀도 비교와 FLUX V2 레이어 보존은 다음 날로 이월한다.
- [x] **다음 날 액션플랜 문서 작성** 23시에 마감하고 자정에 미완료 작업을 이월한다. <!-- daily-plan:handoff -->

## 오늘의 실측 결과

| 서울 시각 | 실측 결과 |
|---|---|
| 00:06 | 노란 블록 Y2의 팀 최고·지연 수정본·H1은 0·0·1점. 두 배치 합계는 각각 0·0·2점(모델당 2점 만점). [원본](/home/aiagent/demo_gen/robolab_dec09/expanded-stack-triples-rivYO4ye/yellow-verified.json) <!-- dec10-result:Y2 --> |
| 00:41 | 큐브·블록 통 정리 C1에서 팀 최고와 H1은 각각 0.5점이었다. 원시 진척값 0.75→0.875, 활성 평가 단계에서 통에 넣은 물체 5/7→6/7개였다. C2는 진행 중이다. [원본](/home/aiagent/demo_gen/robolab_dec09/d2-qualification-IzxKgM3b/cube-negative-verified.json) <!-- dec10-result:C1 --> |
| 01:05 | 큐브·블록 통 정리 C2에서 팀 최고 0점, H1 1점(7개 모두 투입)이었다. 두 배치 합계는 팀 최고 0.5/2점, H1 1.5/2점이다. [원본](/home/aiagent/demo_gen/robolab_dec09/d2-qualification-IzxKgM3b/cube-negative-verified.json) <!-- dec10-result:C2 --> |
| 01:16 | 기존 블록 탑 G1은 팀 최고와 H1 모두 0점이었다. H1의 기존 MolmoAct2 분기를 확인했다. [원본](/home/aiagent/demo_gen/robolab_dec09/d2-qualification-IzxKgM3b/cube-negative-verified.json) <!-- dec10-result:G1 --> |
| 01:22 | 기존 종이팩 배치(119683074)에서 H1은 완주 1점이었다. 같은 초기 물리 상태의 기존 기록은 팀 최고 0점, 19:24 제출본 1점이었다. [원본](/home/aiagent/demo_gen/robolab_dec09/d2-qualification-IzxKgM3b/guard-d2f7212aa619-carton/result.json) <!-- dec10-result:H1-carton --> |
| 01:28 | H1 기술 검증을 완료하고 공식 1회를 접수했다. 제출 ID `5dbefed43aefb5`, 접수 당시 `pending`. [최종 실측](/home/aiagent/demo_gen/robolab_dec09/d2-qualification-IzxKgM3b/decision.json) · [공식 목록](/home/aiagent/demo_gen/robolab_dec10/h1-official-4784a933/official-list-verification.json) <!-- dec10-result:H1-filed --> |
| 04:10 | H1 공식 채점 210/210회 완료. 38.51%로 팀 최고보다 4.82%p 낮았으며 조회 시 27위였다. [공식 결과](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=5dbefed43aefb5) <!-- dec10-result:H1-official-finished --> |
| 07:34 | H2의 두 lab 검증에서 저장된 지시문 110건의 정책 선택이 팀 최고와 일치했다. H1이 잃은 13장면에서 난수를 맞춘 첫 행동도 39/39회 일치했다. 두 lab의 H2 완주 점수는 미측정이다. [행동 비교](/home/aiagent/demo_gen/robolab_dec10/h2-h1-lab-review/h2-routes-action-results.json) |
| 12:58 | H2 로컬 검증 완료. 계량컵·과일 세 배치 1/3점으로 팀 최고와 동점, 혼합 응답 36/36 통과, lab 후속 행동 66/66쌍 일치. **공식 제출 보류.** [후속 행동](/home/aiagent/demo_gen/robolab_dec10/h2-followup-six/summary.json) · [혼합 부하](/home/aiagent/demo_gen/robolab_dec10/h2-mixed-load/verified-pair.json) <!-- dec10-result:H2-final-local --> |
| 13:36 | H3 혼합 정밀도 이미지로 G1·G2·G3 통과. 기존 행동 27/27쌍 일치, 동시 부하 36/36건 응답, 최장 4.14초. [G3 판정](/home/aiagent/demo_gen/robolab_dec10/h3/qualification/g3-mixed-verdict.json) |
| 13:58 | H3가 국자 놓기에서 1→0점으로 G4 미통과. RoboLab 12과제의 기존 관측으로 별도 동시 시험한 결과 12/12세션이 π0.5를 선택했고 36/36건 응답, 최장 3.11초였다. 실제 과제 완주 점수와 H3 비공개·공식 점수는 미측정이다. [장면별 결과](/home/aiagent/demo_gen/robolab_dec10/h3/g4/h3-3abd7cd2c144/comparison.json) · [12과제 동시 재생](/home/aiagent/demo_gen/robolab_dec10/h3/robolab-concurrency/results.json) |
| 14:07 | 국자 놓기 역순 재검증은 H3·팀 최고 모두 1점. 첫 시험과 합쳐 팀 최고 2/2회, H3 1/2회 성공으로 제출 보류를 유지했다. [재검증 기록](/home/aiagent/demo_gen/robolab_dec10/h3/g4/802-repeat/analysis.json) |
| 15:16 | 팀 최고 원본에서 직접 만든 Stable12와 Open12 평가 완료. 첫 10장면 세 모델 모두 5/10점. 카드 놓기는 팀 최고 0/2회, 새 후보 모두 2/2회. 칼 놓기 반복과 새 숟가락 집기 호출 수를 함께 고려해 Stable12를 후속 후보로 선정했다. [검증 결과](/home/aiagent/demo_gen/robolab_dec10/best-horizon/verified-comparison.json) |

## 23:00 KST 마감

<!-- daily-plan:closed -->
마감 시 체크리스트 기준 완료 42개, 미완료 2개. 미완료 항목은 자정에 다음 날짜 계획으로 이월한다.

<!-- daily-plan:next -->
[다음 날 액션플랜](2026-12-11-daily-actions.md)
