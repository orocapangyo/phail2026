# 연구일지 (팀 OPG, PhAIL 2026)

날짜별로 한 일, 확인한 사실, 결정, 다음 할 일을 적습니다. 날짜와 확인된 사건 순서에 따라 오래된 기록부터 적습니다. 새 날짜는 기록 양식 바로 앞에 추가합니다.

- 최종 제출 마감: **2026-12-13 23:59 UTC** (하루 **3회** 제출, 00:00 UTC 초기화 — [12월 4일 주최 측 공지](https://competition.phail.ai/updates))
- 팀 병합 마감: 2026-12-06
- 관련 문서: [STRATEGY.md](STRATEGY.md) · [SETUP.md](SETUP.md) · [MODELS.md](MODELS.md) · [POSITRONIC.md](POSITRONIC.md) · [FAQ.md](FAQ.md) · [DEVIN-RESEARCH-PLAN.md](DEVIN-RESEARCH-PLAN.md)

---

## 2026-11-28 (토): 대회 조사, 문서화, 첫 제출 (Total 34.9%)

**한 일**

- 공식 사이트(홈, Get started, Rules, FAQ)를 읽고 대회 개요를 정리 → [README.md](../README.md), [FAQ.md](FAQ.md) (커밋 `713fda9`)
- positronic 저장소 문서(README, evaluation, local-molmospaces-eval, connect-your-model, model-selection)와 positronic.ro(pricing, docs) 조사 → [POSITRONIC.md](POSITRONIC.md), [MODELS.md](MODELS.md)
- 상위권 전략과 남은 일정 수립 → [STRATEGY.md](STRATEGY.md)
- GPU 서버에서 따라 할 실행 절차 작성 → [SETUP.md](SETUP.md) (위 네 문서는 커밋 `20d81f4`)
- GPU 서버에서 첫 제출 → 아래 "첫 제출 결과"

**확인한 사실**

- 결선 진출은 보드 점수가 아니라 마감 후 **비공개 과제 재실행** 결과로 정하고, 우승은 실제 Franka 로봇 결과로 정함. 보드 과적합보다 일반화가 중요
- 최종 제출물은 **마지막으로 점수가 나온 Stage 2 제출물**. 이전에 더 높은 점수가 있어도 마지막 것이 기준
- 11/25부터 엄격 판정 `strict_v1` 적용 (집기: 3cm 이상 들고 1초 유지 / 놓기: 손을 떼야 함)
- 실행 제약: GPU는 RTX PRO 6000의 1g.24gb MIG(연산 1/4, `sm_120`, cu128 필요), 추론 1회 15초를 넘기면 제출 전체 0점, 동시 에피소드 최대 12개, 네트워크 없음
- 추론 중에도 시뮬레이션 시간이 흐르므로 속도가 점수에 영향
- baseline(11/10 점검표, strict 이전): MolmoSpaces 기준 MolmoAct2 30.6%, GR00T 25.3%, π0.5 17.8%. 상위 팀은 약 64~74%
- FLUX 3, Cosmos 3는 실물·RoboLab 성적이 좋지만 약 35GB가 필요해 그대로는 제출 불가 ([12월 5일 FLUX 양자화 후속 조사](#flux-3-action-droid-양자화-후속-연구))
- 공개 시뮬레이터 데이터와 스크립트 정책으로 학습하는 것은 허용. 대회 평가 실행 데이터(자기 팀 결과 제외)는 학습 금지

**결정**

- 출발 모델: **GR00T N1.7 DROID** (24GB에 들어가고, 공식 파인튜닝 절차가 있음). MolmoAct2는 파인튜닝 절차를 확인한 뒤 전환을 검토
- 핵심 전략: MolmoSpaces에서 **스크립트 전문가 정책으로 성공 시연을 대량 생성**하고 GR00T를 파인튜닝. 시작 자세, 장면, 조명, 카메라 시점, 어깨 카메라 좌우 순서를 무작위화
- 제출 원칙: 로컬 strict 평가에서 이긴 후보만 제출. 12/13에는 새 실험을 하지 않음
- 보조 목표: 오픈소스 write-up 상 (마감 후 7일 안, 12/20까지 공개)

### 첫 제출 결과 (GPU 서버)

- Replay: <https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=6447053d8f86c5e3>
- 에피소드 데이터: 각 파트 replay.json (아래 링크)

| 항목 | 값 |
|---|---|
| 보드 | `competition.sim_stage_2_v5` (`strict_v1` 판정) |
| 팀 / 태그 | OPG#d23caa |
| submission id | `6447053d8f86c5e3` |
| 제출일 | 2026-11-28 |
| 사용 모델 | **π0.5 DROID** (예제 이미지 `positro/pi05-droid:latest`를 그대로 사용) |
| 이미지 | `robertchoi0631/pi05-droid:v1` |
| 이미지 digest | `sha256:7f371ad1548a7d09979cdde1a96c13c9d2ecefc32c5e1057ad66f97d2bcf289f` |
| transaction key | `pi05-droid-v1` |
| **Total** | **34.9%** (0.34879) |
| MolmoSpaces | 26.7% |
| RoboLab | 43.1% |
| 순위 | 23위 (공유 문구 기준 52팀 중, 11-29 확인) |

**파트별 결과** (에피소드 210개)

| 파트 | 에피소드 | 성공 | 시간 초과 | 실패 | 성공률 | 데이터 |
|---|---|---|---|---|---|---|
| MolmoSpaces 표준 | 50 | 2 | 0 | 48 | 4.0% | [json](https://app.positronic.ro/v/kLCLAzcvmAonyfKXmZPceA/replay.json) |
| MolmoSpaces lab | 55 | 26 | 6 | 23 | 47.3% | [json](https://app.positronic.ro/v/5w1VlymZLDkqC9w-Ayoy3w/replay.json) |
| RoboLab 표준 | 50 | 14 | 0 | 36 | 28.0% (부분 점수 포함 약 44.5%) | [json](https://app.positronic.ro/v/V3yD1rHVwG0ffvfGaUytnA/replay.json) |
| RoboLab lab | 55 | 23 | 17 | 15 | 41.8% | [json](https://app.positronic.ro/v/pk9CVfzAPHuzFDEb85zzyQ/replay.json) |

- 점수 계산 확인: MolmoSpaces = (2 + 26) / 105 = 26.7%. RoboLab 43.1%에서 lab 23점을 빼면 표준 과제 부분 점수 합이 약 22.3점(50개 평균 약 44.5%). Total = (26.7 + 43.1) / 2 = 34.9%
- RoboLab 표준 과제의 에피소드별 부분 점수는 replay.json에 없어 위 44.5%는 역산한 값

**같은 보드의 baseline과 비교** (11-29 리더보드 기준)

| | Total | MolmoSpaces | RoboLab |
|---|---|---|---|
| π0.5 baseline | **39.2%** | 32.4% | 46.1% |
| MolmoAct2 baseline | 34.1% | 33.3% | 34.9% |
| **OPG (이번 제출)** | **34.9%** | 26.7% | 43.1% |
| GR00T N1.7 baseline | 29.7% | 29.5% | 29.8% |
| Galaxea G0.5 baseline | 18.8% | 14.3% | 23.4% |
| 1위 (syouya_tobita) | 66.7% | 75.2% | 58.2% |

- **최고 baseline(π0.5 39.2%)보다 4.3%p 낮음.** 결선은 최고 baseline을 이긴 팀만 진출하므로 지금 상태로는 진출 불가
- **주의: 이번 제출물은 π0.5 baseline과 "같은" 예제 이미지(`positro/pi05-droid`)를 그대로 올린 것.** 그런데 π0.5 baseline(39.2% / MolmoSpaces 32.4%)보다 낮은 34.9% / 26.7%가 나옴. 같은 모델·같은 이미지인데 점수 차이가 난 이유를 확인해야 함 (유력: 에피소드 무작위성 + baseline이 더 많은 에피소드로 평가 / 또는 baseline 이미지의 체크포인트·설정이 공개 예제와 다름). 즉 "다른 모델에 뒤진 것"이 아니라 "같은 모델을 돌려 분산으로 밀린 것"에 가까움
- strict 판정 도입 후 baseline 점수가 11/10 점검표보다 달라짐 (예: GR00T MolmoSpaces 25.3% → 29.5%, π0.5 17.8% → 32.4%). [MODELS.md](MODELS.md)의 수치는 구 기준

**관찰**

- **MolmoSpaces 표준 과제가 가장 큰 약점 (2/50)**
  - 집기만 하는 과제 1/18, 집어서 놓기 0/24, 문·서랍 열고 닫기 1/8
  - 성공 2개: "close the table"(12.4초), "pick up the bowl"(22.8초)
  - 실패 에피소드는 모두 과제 제한 시간(20/30/40/45초)을 끝까지 씀. 표준 과제는 lab 과제(최대 240초)보다 시간이 훨씬 짧음 → 추론 속도와 동작 속도가 직접 점수에 걸림
- **lab 과제는 단순 이동·집기에 강하고 복합 조작에 약함** (MolmoSpaces lab, RoboLab lab 합계)
  - "Move ... to the left/right" 13/20
  - 서랍 관련 1/14, 쌓기·뒤집기 0/9
  - 시간 초과 23건: 물체를 다루다 끝내지 못한 경우가 많음
- RoboLab 표준은 "A 또는 B", "하나 넣기" 같은 단일 물체 과제는 성공, 여러 물체를 모두 옮기는 과제(pack, sort, stack)는 실패

**다음에 볼 것**

- MolmoSpaces 표준 실패 영상 몇 개를 보고 원인 분류: 접근 실패 / 잡기 실패 / 들어 올린 뒤 1초 유지 실패 / 시간 부족
- 추론 지연 측정 (`--timing`). 표준 과제 제한 시간이 짧아 지연의 영향이 큼
- 시연 데이터 생성 우선순위: MolmoSpaces 표준의 pick, pick+place, open/close

**열린 질문**

- `positronic eval catalog`의 에피소드 시작 상태를 데이터 생성에 참고해도 되는지 (Discord에 확인 필요)
- strict 판정 도입 후 새 보드에서 baseline과 상위 팀 점수가 얼마인지
- GR00T 학습용 GPU(H100 80GB급)를 어디서 확보할지

---

## 2026-11-29 (일)

### 순위 개선 검토 — 공개 보드와 다음 실험

- **11-29 12시경 KST 공개 보드:** OPG **23위, Total 34.9%** (MolmoSpaces **26.7%** / RoboLab **43.1%**). 최고 베이스라인 π0.5 **39.2%**, 당시 공개 보드 10위 **50.7%**. 두 신규 제출(GR00T·MolmoAct2)은 일지상 채점 대기이며, 확인 시점에 공개 리플레이가 없어 채점 결과는 확인하지 못했다. [공개 리더보드](https://competition.phail.ai/index.html)
- **첫 개선 대상:** π0.5의 MolmoSpaces 표준 **2/50**, 특히 집어서 놓기 **0/24**. 제한 시간 끝까지 실행됐다는 기록만으로 추론 지연이 원인이라고 단정할 수 없다. 플랫폼 커밋 `fcec6e5`에 맞춘 로컬 strict 집기 20개에서는 **MolmoAct2 8/20, GR00T 4/20, π0.5 3/20**. MolmoAct2가 첫 비교 후보지만, 소규모 집기 결과는 전체 점수가 아니다. 공개 베이스라인의 RoboLab은 MolmoAct2 **34.9%**, π0.5 **46.1%**였다.
- **목표와 점수 효과:** 일지의 첫 제출 원점수(0.34879), MolmoSpaces 105개와 두 파트 평균을 기준으로 다른 점수가 같다면 MolmoSpaces **10건 추가 성공 → 39.6%**, **22건 → 45.4%**, 집어서 놓기 **24건 전부 추가 성공 → 46.3%**다. 집어서 놓기만으로는 당시 공개 보드 10위에 못 미치므로 RoboLab 개선도 병행한다. 중간 목표 **45%**, 상위권 실험 목표는 **52%**(예: MolmoSpaces 50% + RoboLab 54%). 공개 보드 기준의 목표이며 결선 보장선은 아니다.

**실험 우선순위 (제안, 미실행)**

1. [ ] **채점 확인과 실패 분류:** 두 신규 제출의 MolmoSpaces/RoboLab/Total을 확인한다. π0.5 리플레이 약 10개를 `접근 / 파지 / 놓기·손 떼기·유지 / 실제 시간 부족`으로 나눈다. π0.5와 MolmoAct2를 같은 공개 연습 에피소드에서 비교하고 에피소드별 실패→성공 및 성공→실패를 기록한다.
2. [ ] **학습 전 단일 변수 실험:** 두 시뮬레이터 점수를 보고 후보를 정한 뒤, 원본 대비 `chunk` 길이 또는 `inference_lead` 중 하나만 바꾼다. 성공률·RoboLab 부분 점수와 함께 12개 혼합 세션의 p99·최대 응답 지연, OOM, 미채점 건수를 확인한다. 대회 환경은 24GB GPU 슬라이스를 공유하고 호출 1회라도 15초 제한을 넘으면 무득점이다. A5000 로컬 통과는 대회 환경 통과의 보장이 아니다. [공식 규칙](https://competition.phail.ai/rules.html)
3. [ ] **반복 실패가 확인되면 표적 학습:** 공개 시뮬레이터에서 해당 동작의 시연을 생성하고, 학습에 쓰지 않은 장면·시작 자세·카메라 순서로 검증한다. MolmoSpaces 개선과 RoboLab 회귀 여부를 함께 확인한다. GR00T는 공식 학습 절차가 있지만 A5000 메모리·속도 실측은 아직 없다. 작은 배치로 학습→체크포인트→이미지 실행까지 확인하고, 그 결과로 유료 GPU 여부를 결정한다.
4. [ ] **최종 후보 고정:** 마감은 **12-13 23:59 UTC / 12-14 08:59 KST**. 공개 보드는 팀 최고 점수를 표시하지만, 결선 심사는 마감 전 **마지막으로 점수를 받은 Stage 2 제출물**을 비공개 과제에서 재평가한다. 마감 직전 새 실험을 피하고 검증한 이미지 digest가 마지막 채점본인지 확인한다. [공식 규칙](https://competition.phail.ai/rules.html)

**계획** ([STRATEGY.md](STRATEGY.md) 일정의 11/28–29 항목)

- [x] GPU 서버 준비물 확인 ([SETUP.md](SETUP.md) 0단계)
- [x] positronic 설치, 팀 등록(`OPG`), 대회 참가 (11-28 π0.5 제출로 확인)
- [x] GR00T N1.7 DROID 예제 이미지 빌드, push, 제출 (`test_policy_image.sh --gpu` 통과 여부는 기록 없음)
- [x] 로컬 strict 평가 환경 구축 (smoke 5개 + 본 평가 20개 × 3모델 완료)
- [x] 약관 동의 후 첫 제출 (11-28에 완료, Total 34.9%)
- [x] 첫 제출에 쓴 모델, 이미지 digest, transaction key를 11-28 항목에 기록 (11-28 「첫 제출 결과」 표)
- [ ] MolmoSpaces 표준 과제 실패 영상 분석

**결과**

| 항목 | 값 |
|---|---|
| 서버 사양 (GPU, 디스크) | 로컬 빌드 서버 NVIDIA RTX A5000 24GB ×2 |
| 사용 모델 | **GR00T N1.7 DROID** (예제 이미지 `positro/gr00t-n17-droid:latest` 그대로) |
| 이미지 | `robertchoi0631/gr00t-n17-droid:v1` |
| 이미지 digest | `sha256:790b31959c8dc732f755aa06b5bceb406f25b468917b8649ebd504812f5a16c9` |
| 이미지 크기 (압축 해제, 로컬 디스크) | 37.7GB (제한 55GB 이내) |
| 로컬 strict smoke (5개) | *(미실시 — 예제 이미지라 생략하고 바로 제출)* |
| 로컬 strict (20개) | *(미실시)* |
| 제출 transaction key / submission id | `gr00t-n17-droid-v1` / `39c6c2bcf6a84e0d` |
| 제출 접수 시각 | 2026-11-29 00:19 UTC |
| 보드 점수 (MolmoSpaces / RoboLab / Total) | **24.8% / 33.4% / 29.1%** (채점 완료 11-29). 세부: molmo.stage_2 0.14, molmo.lab_v5 0.345, robolab.stage_2 0.422, robolab.lab_v5 0.255. [replay](https://app.positronic.ro/v/7d/J_otZecrfoRffPLjS194Fg/) |

**메모 / 문제**

- π0.5(어제, 34.9%)와 GR00T baseline(11-29 리더보드 29.7%)을 같은 보드에서 직접 비교하려는 목적. GR00T는 공식 파인튜닝 절차가 있어 향후 파인튜닝 출발점 후보
- 예제 이미지를 그대로 올린 것이므로 이번 점수는 "GR00T baseline을 우리 환경에서 재현"하는 성격. 분산 확인용

**다음 할 일**

- [x] 채점 완료 후 MolmoSpaces/RoboLab/Total을 위 표와 baseline 비교표에 기록
- [x] π0.5 vs GR00T 중 어느 쪽을 파인튜닝 출발점으로 삼을지 결정 → 11-30 「학습 대상 모델 변경: MolmoAct2 → π0.5 (openpi)」에서 π0.5로 확정.

**주최측 공지 (이메일 수신, 11-29)**

- **평가셋 교체 초기 불안정 해소**: 새 평가셋에서 스케일링 문제와 새 채점 로직 버그가 있어 에러·긴 큐가 발생했음. 그로 인해 실패한 시도는 모두 환불 또는 재실행 처리함. 현재는 수정됐다고 보며, 여전히 문제가 보이면 알려달라고 함
- **하루 제출 한도 2회로 상향** (until further notice)
- **활성 팀에 Positronic 플랫폼 크레딧 20개 지급**: 시뮬레이션 또는 실물 로봇 실험용. "활성 팀" = 최근 7일 내 baseline 모델 하나 이상을 이긴 제출이 있는 팀. 매주 추가 지급 예정이며, 이번 주 자격 팀은 오늘(11-29) 이메일로 바우처 수령
- **피드백 요청**: 이메일 회신 또는 Discord `#competition` 채널
- **오피스아워 추가 예정**: 참가자 시간대 조율 중이며, 다음 세션은 일본 친화적 시간대로 진행 예정

> 참고: 우리(OPG)가 20 크레딧 자격을 얻으려면 "최근 7일 내 baseline 하나 이상을 이긴 제출"이 필요. 어제 π0.5 제출(34.9%)은 최고 baseline(π0.5 39.2%)에는 못 미쳤으나, GR00T(29.7%)·MolmoAct2(34.1%)·Galaxea(18.8%) baseline보다는 높아 자격 조건(하나 이상 상회)을 충족. → 아래 바우처 수령으로 확정

**바우처 수령 (20 크레딧, 이메일 수신 11-29)**

- Stage 2 활성 팀 자격으로 **Positronic 플랫폼 크레딧 20개** 지급받음 (시뮬레이션 평가 또는 실물 로봇 실험용)
- 바우처 코드: **`.env`의 `VOUCHER_CODE` 참조** (보안상 일지에 평문 기록 안 함. 1회용, **2027-02-26 만료**)
- 수령: `positronic account redeem --code=<VOUCHER_CODE>` → **11-29 redeem 완료**, org `user-7e5a230cefc0868a`에 20.00 크레딧 적립
- 사용 시 `--org=<수령 시 출력되는 org>` 플래그를 붙이면 **일일 대회 제출 쿼터가 아니라 크레딧을 소모** (positronic 0.4.6 이상 필요)

**크레딧으로 할 수 있는 실험 (이메일 예시)**

| 용도 | 명령 | 비용 |
|---|---|---|
| RoboLab 12개 과제 시뮬 평가 | `positronic eval run --eval=robolab.subset_12 --policy-image=<img> --org=<org>` | 최대 3 크레딧 |
| **실물 Franka 로봇** 2개 과제 × 2 에피소드 | `positronic eval run --from-file=robot.yaml --org=<org>` | 최대 14 크레딧 |
| 크레딧으로 가능한 전체 과제·가격 목록 | `positronic eval catalog` | — |

`robot.yaml` 예시 (실물 로봇):

```yaml
rig_shape: franka
tasks: [marker-in-mug, sponge-in-bowl]
endpoints:
  - name: my-policy
    kind: image
    wire: websocket
    image: <your image>
episodes_per_endpoint: 2
cap_per_episode_sec: 90
policy_preset: production
```

> 활용 메모: 20 크레딧은 **대회 제출 쿼터와 별개**다. 실물 로봇 1회(최대 14 크레딧)는 비싸니, 결선 진출 가능성이 있는 후보가 나왔을 때 아껴 쓰는 게 합리적. 당장은 `robolab.subset_12`(최대 3 크레딧) 같은 저비용 시뮬 평가로 제출 쿼터를 아끼며 후보를 거르는 용도로 쓰는 것을 검토

**2번째 제출: MolmoAct2 DROID (11-29)**

| 항목 | 값 |
|---|---|
| 사용 모델 | **MolmoAct2 DROID** (예제 이미지 `positro/molmoact2-droid:latest` 그대로) |
| 이미지 | `robertchoi0631/molmoact2-droid:v1` |
| 이미지 digest | `sha256:27e7a7581a59b1c9aa0e292d8c4b3476700a83f14a7c9fa75f13e8159313a2a0` |
| 이미지 크기 (압축 해제, 로컬 디스크) | 31.1GB (제한 55GB 이내) |
| 제출 transaction key / submission id | `molmoact2-droid-v1` / `6b3ccdabaa371d0a` |
| 보드 점수 (MolmoSpaces / RoboLab / Total) | **39.0% / 31.2% / 35.1%** (채점 완료 11-29). 세부: molmo.stage_2 0.22, molmo.lab_v5 0.545, robolab.stage_2 0.215, robolab.lab_v5 0.40. [replay](https://app.positronic.ro/v/7d/MB1S2rZkZEQCyodnCpAITw/) |

- 오늘 하루 2회 쿼터를 모두 사용 (1회차 GR00T `39c6c2bcf6a84e0d`, 2회차 MolmoAct2 `6b3ccdabaa371d0a`)
- 목적: MolmoAct2는 baseline 중 **MolmoSpaces 점수가 가장 높아**(신 보드 33.3%), 우리 최대 약점(표준 과제)에서 π0.5·GR00T보다 나은지 직접 비교

**보드 채점 결과 — 3모델 비교 (11-29)**

Total 공식: 파트 = (stage_2×50 + lab_v5×55) / 105 (에피소드 가중평균), Total = (MolmoSpaces + RoboLab) / 2. π0.5 재현값(34.9%)이 기존 기록과 일치해 공식 검증됨.

| 모델 | molmo.std | molmo.lab | robo.std | robo.lab | **MolmoSpaces** | **RoboLab** | **Total** |
|---|---|---|---|---|---|---|---|
| π0.5 | 0.04 | 0.473 | 0.445 | 0.418 | 26.7% | 43.1% | 34.9% |
| GR00T N1.7 | 0.14 | 0.345 | 0.422 | 0.255 | 24.8% | 33.4% | 29.1% |
| **MolmoAct2** | 0.22 | 0.545 | 0.215 | 0.40 | **39.0%** | 31.2% | **35.1%** |

분석 (3모델 보드 채점 모두 확정):

1. **MolmoAct2가 Total 1위 (35.1%)** — π0.5(34.9%)를 0.2%p 차로 근소하게 앞섬. 사실상 동률이나, **구성이 정반대**다: MolmoAct2는 MolmoSpaces를 크게 이기고(39.0 vs 26.7) RoboLab에서 크게 짐(31.2 vs 43.1). 둘이 상쇄돼 Total이 비슷
2. **MolmoAct2가 우리 약점축(MolmoSpaces)에서 압도적 1위 (39.0%).** 표준 과제 molmo.std 0.22는 π0.5 0.04의 5.5배. **로컬 strict 20개의 상대 순위(MolmoAct2 최고)가 보드에서 재현** → "로컬 상대 비교는 믿을 만하다"가 보드로 검증됨 (이번 실험의 가장 큰 수확) *(정정 11-30: MolmoAct2 num_steps=20은 로컬 0.300 > 0.200이었으나 보드에서는 악화. 로컬 20개의 보드 예측력은 낮다 — 11-30 「num_steps=20」 채점 결과 참조)*
3. **MolmoAct2의 약점은 RoboLab** (robo.std 0.215 vs π0.5 0.445). 모델이 MolmoSpaces↔RoboLab을 맞바꾸는 양상. **RoboLab 회귀만 막으면** MolmoAct2가 두 축 모두에서 앞설 잠재력
4. **GR00T는 예제 그대로는 꼴찌 (29.1%).** molmo.std는 π0.5보다 높지만(0.14 vs 0.04) lab 두 파트가 크게 낮아 Total 역전. GR00T baseline 29.7%를 우리 환경에서 재현(분산 내)
5. **결선 관점**: 세 제출 모두 **최고 baseline π0.5 39.2%에 못 미침** (우리 최고가 MolmoAct2 35.1%). 예제 이미지만으로는 결선 진출선을 못 넘으니 실제 개선(파인튜닝/추론 설정)이 필수

**결정: 출발 모델 = MolmoAct2**
- 근거: 우리 약점(MolmoSpaces)에서 천장이 가장 높고(39.0%), Total도 이미 최고(35.1%). 로컬 평가로 빠르게 검증 가능함이 입증됨
- 핵심 과제: **RoboLab 회귀 방지** (MolmoAct2 31.2% → 최소 π0.5 수준 43%에 근접시키기). MolmoSpaces 39%를 유지하며 RoboLab을 끌어올리면 단독 선두
- 다음: MolmoAct2 기준 학습 없는 단일 변수 실험(chunk/inference_lead) → 표적 파인튜닝. 20 크레딧으로 `robolab.subset_12` 돌려 RoboLab 변화를 싸게 모니터링

### 11-29 Stage 2 제출 후속 — 2026-11-29 12:44 KST 확인

<!-- phail-platform-result:39c6c2bcf6a84e0d -->

**GR00T N1.7 (`39c6c2bcf6a84e0d`): `finished`.** Positronic의 제출 ID별 읽기 전용 조회(`phail_opg_two_results.py`)에서 네 평가가 모두 완료됐다(210/210 처리, 미처리 0; 처리 건수는 성공 건수가 아님).

| 플랫폼 평가 키 | `primary` 원점수 | 처리/전체 |
|---|---:|---:|
| `molmo.stage_2` | 0.14 | 50/50 |
| `molmo.lab_v5` | 0.34545454545454546 | 55/55 |
| `robolab.stage_2` | 0.4223666685819626 | 50/50 |
| `robolab.lab_v5` | 0.2545454545454545 | 55/55 |

파트·Total 집계 필드와 세부 과제별 이름·가중치, 부속 실패 원인 코드는 이번 조회 출력에 없다. 아래 수치는 위 「보드 채점 결과 — 3모델 비교 (11-29)」에 기록된 방식으로 원점수를 재계산한 값이며, 같은 ID의 기존 보드 점수 기록(24.8% / 33.4% / 29.1%)과 표기 자릿수에서 일치한다. 플랫폼 API에서 공식 집계 필드를 직접 확인한 값이나 현재 공개 보드 최고점은 아니다.

- **MolmoSpaces:** `(50×0.14 + 55×0.34545454545454546) / 105` ≈ `26.000000 / 105` = **24.8%** (`0.2476190476`). 기존 OPG π0.5의 26.7% 대비 **−1.9%p**.
- **RoboLab:** `(50×0.4223666685819626 + 55×0.2545454545454545) / 105` ≈ `35.118333 / 105` = **33.4%** (`0.3344603184`). 기존 OPG π0.5의 43.1% 대비 **−9.7%p**.
- **Total:** 두 파트의 산술평균 = **29.1%** (`0.2910396830`). 기존 OPG π0.5의 34.9% 대비 **−5.8%p**, 당시 최고 베이스라인 π0.5의 39.2% 대비 **−10.1%p**. 비교 기준은 이 일지의 「2026-11-28 (토): 대회 조사, 문서화, 첫 제출 (Total 34.9%)」에 기록된 값이다.

**해석:** 관측된 하락폭은 MolmoSpaces보다 RoboLab에서 컸다. 기존 π0.5 기록과 비교하면 MolmoSpaces `stage_2`는 높았지만, 두 환경의 `lab_v5` 원점수는 낮았다. 제출 1회씩의 관측 차이이므로 모델 자체의 우열이나 하락 원인으로 확정할 수 없다. 에피소드·시드와 실행 조건이 일치했다는 확인도 없다.

**아직 남은 판단:** 동일 시각 MolmoAct2(`6b3ccdabaa371d0a`)는 `running`이었다. 이전 부분 점수를 최종 결과로 취급하지 않는다. 최종 RoboLab과 Total을 확인한 뒤, π0.5를 대조군으로 두고 동일 과제·시드·`strict_v1` 조건에서 먼저 RoboLab `lab_v5`의 격차가 재현되는지 확인한 다음 두 파트와 Total을 함께 비교하는 실험을 제안한다. 과제별 점수와 추론 타임아웃을 별도로 집계한다. 담당자·기한은 미정이며, 실험은 이번에 실행하지 않았다.

### 11-29 Stage 2 제출 후속 — 2026-11-29 13:01:58 KST 확인

<!-- phail-platform-result:6b3ccdabaa371d0a -->

**MolmoAct2 (`6b3ccdabaa371d0a`): `finished`.** Positronic 제출 ID별 읽기 전용 조회에서 네 평가 210/210건 처리(성공 횟수 아님), 미처리 0건을 확인했다.[1]
GR00T N1.7(`39c6c2bcf6a84e0d`)도 동일 조회에서 `finished`로 재확인했으며, 앞의 12:44 KST 기록은 그대로 둔다.[1][2]

| 플랫폼 평가 키 | `primary` 원점수 | 처리/전체 |
|---|---:|---:|
| `molmo.stage_2` [1] | 0.22 | 50/50 |
| `molmo.lab_v5` [1] | 0.5454545454545454 | 55/55 |
| `robolab.stage_2` [1] | 0.21493333518505098 | 50/50 |
| `robolab.lab_v5` [1] | 0.4 | 55/55 |

**재계산 집계(공식 집계 필드 아님).** 이 일지의 「보드 채점 결과 — 3모델 비교 (11-29)」에 적힌 방식인 파트별 `(50×stage_2 + 55×lab_v5) / 105`, Total은 두 파트의 산술평균을 적용했다.[2]
허용 필드에는 플랫폼의 공식 파트·Total 및 집계 원점수, 세부 과제명·과제별 가중치, 부속 실패 원인 코드가 없어 직접 확인하지 못했으며, 이 값은 현재 공개 보드 최고점과도 구분한다.[1][2]
이미 갱신된 일지의 MolmoAct2 보드 점수 표기(39.0% / 31.2% / 35.1%)와는 표시 자릿수에서 일치한다.[1][2]

- **MolmoSpaces:** `41.000000 / 105 ≈ 0.3904761905` → **39.0%**, 기존 OPG π0.5 26.7% 대비 **+12.3%p**.[1][2]
- **RoboLab:** `32.746667 / 105 ≈ 0.3118730168` → **31.2%**, 기존 OPG π0.5 43.1% 대비 **−11.9%p**.[1][2]
- **Total:** `0.3511746036` → **35.1%**, 기존 OPG π0.5 34.9% 대비 **+0.2%p**, 당시 최고 베이스라인 π0.5 39.2% 대비 **−4.1%p**.[1][2]
GR00T 재계산 Total은 29.1%로, 각각 **−5.8%p**, **−10.1%p**였다.[1][2]
비교 기준은 「2026-11-28 (토): 대회 조사, 문서화, 첫 제출 (Total 34.9%)」의 표시값이다.[2]
해당 절의 ‘205개’ 표제(11-30에 210개로 정정)와 표의 에피소드 수 합계(210개)가 불일치하므로 π0.5의 표본 수를 전제로 한 불확실성 추정은 하지 않았다.[1][2]

**해석:** MolmoAct2의 MolmoSpaces 이득을 RoboLab 손실이 거의 상쇄했다.[1][2]
RoboLab에서 MolmoAct2의 `lab_v5`는 GR00T보다 높지만(0.400 vs 0.255), `stage_2`는 더 낮다(0.215 vs 0.422).[1]
OPG π0.5 기록과 비교해도 MolmoAct2의 RoboLab 격차는 `lab_v5`(0.400 vs 약 0.418)보다 `stage_2`(0.215 vs 역산 약 0.445)에 집중된다.[1][2]
에피소드·시드·실행 조건의 일치가 확인되지 않은 단일 제출 차이이며, +0.2%p로 모델 우위나 실패 원인을 판정할 수 없다.[1][2]

**다음 실험 제안(미실행, 담당·기한 미정).** 후보 선정의 관건은 MolmoAct2의 MolmoSpaces 이득을 유지하면서 RoboLab 하락을 줄일 수 있는지다.[1][2]

1. **우선: MolmoAct2 vs π0.5.** 같은 과제·시드·런타임·`strict_v1` 조건에서 RoboLab `stage_2`를 먼저 비교하고, `lab_v5`는 대조로 함께 측정한다(패턴 비교용 GR00T 포함).[1][2]
과제별 `primary`, 성공·부분 점수, 실패 유형·타임아웃, 추론 지연 p50/p95를 따로 기록해 동일 입력에서도 격차가 재현되는지 확인한다.
2. **후보 선택: 네 평가와 보류 시드로 검증.** 같은 조건에서 양쪽 파트와 Total을 함께 재계산하고, 여러 시드에서 짝지은 차이와 불확실성 범위를 보고한다. MolmoAct2 변경안은 MolmoSpaces 이득을 유지하면서 RoboLab을 회복해 π0.5 대비 Total 개선이 반복될 때만 우선하고, 아니면 π0.5를 유지해 MolmoSpaces 개선안을 비교한다. GR00T 예제는 우선 후보에서 제외하며, 로컬 집기 20건이나 한 파트 개선만으로 전체 후보를 확정하지 않는다.[1][2]

Sources:
[1] Positronic 플랫폼 제출 상태 조회 (`6b3ccdabaa371d0a`, `39c6c2bcf6a84e0d`, 2026-11-29 13:01:58 KST). 인증이 필요한 조회이며 원본 응답은 공개 저장소에 포함하지 않았다.
[2] 이 연구일지의 11-29 집계식·GR00T 후속 및 11-28 첫 제출 기록.

**일지 검토와 다음 계획 (11-29)**

검토에서 나온 판단

1. **제출 1회로는 모델 차이를 가를 수 없다.** 같은 π0.5 예제 이미지가 우리 제출 34.9%, baseline 39.2%. MolmoSpaces와 RoboLab이 각각 에피소드 105개라 성공률 30~40%에서 파트 점수의 표준오차는 약 ±4.5%p, Total은 약 ±3%p, 두 제출의 차이는 약 ±4.5%p. GR00T·MolmoAct2 결과가 π0.5와 5%p 안쪽이면 우열을 판단하지 않는다
2. **예제 이미지 그대로는 결선 불가.** 최고 baseline(39.2%)을 비공개 재실행에서 확실히 이겨야 하므로 파인튜닝 같은 실제 개선이 필요. 남은 기간 14일, 제출 약 28회
3. **로컬 평가 환경이 없다** (검토 시점 기준. 같은 날 구축 완료 — 아래 「로컬 strict 평가 환경 구축」). `franka_pick_mini_strict`(20개)는 표준오차가 약 ±10%p라 순위 판단에는 못 쓰고, 오류 확인과 지연 측정용으로 쓴다
4. **학습 GPU가 미정.** 서버는 A5000 24GB ×2인데 GR00T 파인튜닝은 배치 64 기준 약 50GB 필요. 배치 축소, LoRA, Nebius H100 대여 중 결정해야 함
5. **최대 약점은 MolmoSpaces 표준 과제(2/50).** 제한 시간 20~45초라 추론 지연과 chunk 설정만으로도 개선 여지가 있다. 학습 없이 시도할 수 있는 가장 싼 개선

일정

| 기간 | 할 일 | 제출 (하루 2회) |
|---|---|---|
| 11-29~30 | GR00T·MolmoAct2 점수 기록. 로컬 strict 평가 구축 (smoke 5 → 20). `--timing`으로 세 모델 추론 지연 측정. MolmoSpaces 표준 실패 영상 10개 원인 분류. **학습 GPU 결정** | 없음 (결과 대기) |
| 12-1~2 | 출발 모델 확정 (5%p 이내 차이면 파인튜닝 절차가 있는 GR00T). 학습 없는 개선: chunk 길이, `inference_lead`, bf16. 스크립트 전문가 정책 작성 시작 (pick → pick+place → open/close) | 추론 설정 변경판 1~2개 |
| 12-3~5 | 무작위화 시연 데이터 생성 (수백 개 이상). 첫 파인튜닝. 로컬에서 오류와 지연 확인 | 첫 파인튜닝 모델 |
| 12-6 | **팀 병합 마감.** GPU나 인력이 부족하면 병합 여부 결정 | |
| 12-6~10 | 반복 개선: 데이터 양과 다양성, 학습 스텝. 유망 후보는 같은 이미지를 두 번 제출해 분산 확인 | 하루 2회 |
| 12-11~12 | 최종 후보 확정. 크레딧으로 실물 로봇 점검 1회 (최대 14 크레딧) | 최종 후보 |
| 12-13 | 새 실험 금지. 마지막으로 점수가 나온 제출물이 최종 후보인지 확인 | 필요할 때만 |

크레딧 20개 사용처

- `robolab.subset_12`보다 약점인 MolmoSpaces 평가를 늘리는 쪽이 유리할 수 있음 (MolmoSpaces는 에피소드당 약 $0.16). `positronic eval catalog`에서 크레딧 가격을 먼저 확인
- 실물 로봇 점검은 최종 후보에 1회만

바로 할 일

- [x] 학습 GPU 결정 (A5000 축소 학습 / H100 대여) → 2× A5000 DeepSpeed ZeRO-3 (11-30)
- [x] 로컬 strict 평가 구축 (아래 "로컬 strict 평가 환경 구축" 참조). 세 모델 지연 측정은 아직
- [ ] `positronic eval catalog`로 크레딧 과제와 가격 확인

**로컬 strict 평가 환경 구축 (11-29)**

보드와 같은 `strict_v1` 판정으로 로컬에서 점수를 내는 환경을 구축하고 검증 완료.

- **구성**: Docker GPU 접근 확인(A5000 24GB ×2) → 자산 디렉터리 생성 → 정책 서버 컨테이너 기동 → `positronic eval run --policy=.remote`로 평가
- **포트 주의**: 호스트 포트 **8000은 무관한 서비스(`mdbot-mdbot-1`)가 점유 중**. 정책 서버를 **8001**에 매핑하고 평가도 `--policy.address.port=8001`로 실행함. (SETUP.md 문서는 8000 기준이므로 이 서버에서는 8001로 읽을 것)
- **자산**: 첫 실행 시 MolmoSpaces 소스·자산 다운로드. 캐시 약 7GB가 `~/.cache/positronic/molmospaces`에 저장됨 (`MLSPACES_ASSETS_DIR=~/molmospaces/assets`, `MLSPACES_CACHE_DIR=~/molmospaces/cache`)
- **버전 정합 (11-29 조치)**: 최초 설치는 핀 없이 main HEAD를 받아 `bba4e91`(11-28)이 깔렸고, 플랫폼 채점판 `fcec6e5`(11-26)보다 **17개 커밋 최신**이라 채점 로직이 다를 수 있었음. → **플랫폼 커밋으로 고정 재설치해 정합 완료**:
  ```bash
  uv tool install --force --managed-python --python 3.13 \
    'positronic @ git+https://github.com/Positronic-Robotics/positronic@fcec6e5812cd93a2d0ed568edece887486e42ea7'
  ```
  이제 로컬 평가의 strict_v1 판정·harness가 보드와 동일. 단 **플랫폼이 채점판을 업데이트하면 다시 벌어질 수 있으니**, eval 실행 시 경고에 찍히는 플랫폼 커밋을 주기적으로 확인해 맞출 것. (버전을 맞춰도 과제 셋·하드웨어 차이는 남으므로 로컬 절대값≠보드 원칙은 유지)
  - 주의: 이 재설치는 **버전 정합 전에 측정한 로컬 strict 20개 결과(π0.5 0.150 / GR00T 0.150 / MolmoAct2 0.400)가 구 버전(`bba4e91`) 기준**임을 뜻함. → **새 버전으로 재측정 완료**(아래 "로컬 strict 20개 결과" v1/v2 표). 버전 영향은 작았음

검증 결과 (π0.5 이미지, smoke 5개):

| 항목 | 값 |
|---|---|
| eval | `molmo.franka_pick_mini_strict_smoke` (5 에피소드) |
| 점수 | **0.000 / 5 (0 unscored)** |
| policy_dt | 66.0 ms (eval config) / task_horizon 20초 = 303 스텝 |
| 출력 | `~/evals/strict_smoke/` (에피소드 데이터 저장, dataset-viewer로 열람 가능) |

- `0 unscored` = 크래시·지연 초과 없이 5개 모두 정상 채점됨 → **파이프라인 정상**
- 점수 0/5는 π0.5 보드 MolmoSpaces 표준 4%(2/50) 기준 통계적으로 정상 범위 (기대 성공 약 0.2개). 즉 로컬 환경이 보드 동작을 재현

재현 명령 (이 서버 기준, 포트 8001):

```bash
export MLSPACES_ASSETS_DIR=~/molmospaces/assets MLSPACES_CACHE_DIR=~/molmospaces/cache
docker run --rm --name policy-server --gpus '"device=0"' -p 8001:8000 <image>   # 터미널 1
positronic eval run --eval=molmo.franka_pick_mini_strict_smoke \
  --policy=.remote --policy.address.host=localhost --policy.address.port=8001 \
  --output_dir=~/evals/strict_smoke                                             # 터미널 2
```

**로컬 strict 20개 결과 (`molmo.franka_pick_mini_strict`, 11-29)**

3모델을 **GPU 2장에 "2개 + 1개"로 병렬** 평가. 모델 서버가 가벼워(π0.5 ~8.4GB, GR00T ~6.5GB, MolmoAct2 ~8.7GB) 포트/GPU/output_dir만 분리하면 동시 실행 가능.

두 positronic 버전으로 측정 (v1 = 구 `bba4e91`, v2 = 플랫폼 정합 `fcec6e5`). 각 20 에피소드, 모두 `0 unscored`:

| 모델 | v1 `bba4e91` | v2 `fcec6e5` (플랫폼 정합) |
|---|---|---|
| π0.5 | 0.150 (3/20) | **0.150 (3/20)** |
| GR00T N1.7 | 0.150 (3/20) | **0.200 (4/20)** |
| MolmoAct2 | 0.400 (8/20) | **0.400 (8/20)** |

- **MolmoAct2가 두 버전 모두에서 뚜렷이 앞섬 (0.40 vs 0.15~0.20).** 우리 최대 약점인 MolmoSpaces pick 과제에서 π0.5·GR00T보다 낫다는 신호이며, **보드 baseline 순위(MolmoSpaces에서 MolmoAct2 최고)와 방향 일치**
- **버전 정합의 영향은 작음**: π0.5·MolmoAct2는 v1=v2 완전 동일, GR00T만 0.150→0.200. 단 20개 기준 ±10%p 노이즈라 GR00T 변동은 **버전 효과인지 표본 분산인지 구분 불가**. 결론적으로 버전 차이가 로컬 점수를 크게 흔들지는 않음 → 과거 v1 결과도 폐기할 필요 없음
- **MolmoAct2 우위는 버전에 무관하게 재현됨** → "로컬 상대 비교는 믿을 만하다"는 근거가 강해짐. 단 0.40 vs 0.20도 20개 기준 약 1.4σ라 통계적 확정은 여전히 이름. 확증은 더 많은 에피소드(크레딧) 필요
- π0.5·GR00T의 우열은 20개로는 판단 불가 (v2에서 0.150 vs 0.200이나 노이즈 범위)
- **로컬 ↔ 보드 직접 비교는 금지**: 로컬 `franka_pick_mini_strict`(20개)는 보드와 과제 셋·표본이 달라 절대값 비교 무의미. 어디까지나 **모델 간 상대 비교와 오류·지연 확인용**
- **병렬 평가 권장 방식 = "2개 모델 + 1개 모델" (GPU 2장 기준, 안전)**
  - 모델 1개 파이프라인 = 서버(6.5~8.7GB) + MuJoCo sim 렌더링(~2.5GB) ≈ **9~11GB**
  - **GPU 2장에 2+1로 분산**: 한 장에 파이프라인 1개(여유), 다른 장에 2개(합 ~22GB). 한 장에 2개를 얹을 때가 24GB에 빠듯하므로, **가장 무거운 모델은 혼자 쓰는 GPU에 두는 것**이 안전
  - 실측: GPU0 ~11GB(평가 1개) / GPU1 ~9GB(평가 1개)로 2개 완전 병렬은 여유. MolmoAct2를 GPU0에 추가로 얹었을 때 ~20GB까지 찼으나 OOM 없이 완주 → 한 장 2개도 가능하되 **여유가 작아 `nvidia-smi` 모니터링 권장**
  - 각 평가의 sim은 `CUDA_VISIBLE_DEVICES`로 해당 서버와 같은 GPU에 고정해 충돌 방지
  - 결론: **GPU 2장으로는 "2+1"이 안전한 상한.** 3개를 완전 동시(한 장 2개 + 한 장 1개)로 돌릴 수도 있으나 빠듯한 GPU에서 OOM 위험이 있어, 안전을 우선하면 2개 병렬 후 1개를 이어받는 편이 낫다

**다음 할 일 (로컬 평가 관련)**

- [x] 본 평가 `molmo.franka_pick_mini_strict`(20개) 실행해 π0.5 로컬 점수 측정 → 0.150
- [x] GR00T·MolmoAct2 로컬 점수 채우기 (각 0.150 / 0.400)
- [ ] 실패 에피소드를 dataset-viewer로 보고 원인 분류 (접근/잡기/1초 유지/시간 부족)
- [ ] 추론 지연 측정 (표준 과제는 제한 시간이 짧아 지연이 점수에 직접 영향)

**학습 GPU 검토: A5000에서 GR00T 파인튜닝이 가능한가 (11-29)**

출처: positronic [nebius-competition.md](https://github.com/Positronic-Robotics/positronic/blob/main/docs/nebius-competition.md) "Fine-tune GR00T on demonstrations", `positronic/vendors/gr00t/README.md`, `positronic/vendors/gr00t/train.py`, `docker/docker-compose.yml`

크레딧 확인

- 받은 20 크레딧은 **Positronic 플랫폼 크레딧**이라 평가와 실물 로봇에만 쓸 수 있음. Nebius GPU(H100 등) 대여에는 못 씀
- Nebius GPU 크레딧은 상금과 얼리버드($100, 11-02 종료)로만 지급되므로 우리에게 없음. Nebius H100을 쓰려면 자비 결제 (계정에 카드 등록 필요, Terms 8.4절)

확인한 사실

- 공식 가이드: 기본 배치 64에서 GPU 메모리 약 50GB 필요. H100 80GB 권장, **L40S 48GB로도 부족**. A5000 24GB는 언급 없음
- `groot-train` 옵션은 `--batch_size`(기본 64), `--learning_rate`, `--num_train_steps`, `--save_steps`, `--num_workers`, `--resume`, `--override_pretraining_statistics`
- **LoRA, gradient accumulation 옵션은 래퍼에 없음.** NVIDIA `launch_finetune.py`에 있는지는 미확인
- 래퍼가 `--num_gpus 1`을 고정 → **A5000 2장을 같이 쓰려면 `train.py` 수정 필요**
- `--resume=True`로 이어서 학습 가능 (클라우드로 옮겨 이어 가기도 가능)
- 체크포인트 1개 약 24GB (optimizer 상태 약 12GB 포함). `save_steps`를 너무 작게 잡지 말 것
- 배치를 줄이면 24GB에 들어갈지는 문서로 판단 불가 (가중치와 optimizer 고정 메모리 크기를 모름) → **직접 시험**

A5000 시험 절차 (30분~1시간, 예제 시연 10개로 파이프라인과 메모리만 확인. 성능 향상은 기대하지 않음)

```bash
# positronic 소스에서: 변환
uv run --extra lerobot_0_3_3 python -m positronic.vendors.lerobot_0_3_3.to_lerobot convert \
  --dataset=@positronic.cfg.ds.transform \
  --dataset.base=@positronic.cfg.ds.sim.molmo_pick_demos \
  '--dataset.transforms=["@positronic.vendors.gr00t.recipes.droid_molmo"]' \
  --output_dir=$HOME/groot-data/datasets/molmo_pick_demos

# 예제 이미지에서 가중치 복사 (HF 토큰 불필요)
mkdir -p ~/.cache/huggingface
cid=$(docker create positro/gr00t-n17-droid:latest)
docker cp "$cid":/opt/hf/. ~/.cache/huggingface/ && docker rm "$cid"

# positronic/docker 에서: GPU 1장, 배치 16, 짧게
cd positronic/docker
docker compose run --rm -v "$HOME/groot-data:/data" \
  -e CUDA_VISIBLE_DEVICES=1 \
  -e HF_HUB_OFFLINE=1 -e TRANSFORMERS_OFFLINE=1 -e GROOT_PATCH_MISTRAL=1 -e WANDB_MODE=offline \
  groot-train \
  --input_path=/data/datasets/molmo_pick_demos --output_path=/data/checkpoints \
  --exp_name=a5000_bs16 --batch_size=16 \
  --learning_rate=2e-5 --num_train_steps=200 --save_steps=200
# 다른 터미널: watch -n 2 nvidia-smi
```

- 로컬 평가가 정책 서버로 GPU 0을 쓰므로 학습 시험은 GPU 1(`CUDA_VISIBLE_DEVICES=1`)로 잡음. compose의 GPU 설정 안에서 이 변수가 그대로 먹히는지는 미확인. 다른 GPU에 메모리가 잡히면 기록

결과별 판단

| 결과 | 판단 |
|---|---|
| 배치 16이 20GB 이하로 돎 | 배치 32도 시도. A5000 학습 가능 |
| 배치 16에서 OOM | 8, 4로 축소. 4에서도 OOM이면 A5000 불가 → 클라우드 |
| 배치 4~8에서만 돎 | 학습은 되지만 작은 배치로 불안정할 수 있음. 학습률을 낮추거나 본 학습만 클라우드 |

학습 시험 결과 (2026-11-29 실행 완료)

**최종 결론: 단일 A5000는 불가하지만, A5000 2장을 DeepSpeed ZeRO-3로 묶으면 GR00T N1.7 파인튜닝이 자체 하드웨어로 가능. 클라우드 불필요.** (11월 30일 「2× A5000 DeepSpeed ZeRO-3 — 성공」 참조)

**(단일 GPU) 결론: 단일 A5000 24GB로는 GR00T N1.7 파인튜닝 불가. bf16·gradient checkpointing 패치를 적용해도 OOM.**

파이프라인은 끝까지 검증됨(데이터 변환 → 가중치 → 이미지 → venv → 모델 로드 → 학습 스텝 진입). 실패 지점은 항상 **첫 optimizer step 전후의 CUDA OOM**이며, 설정과 무관하게 peak가 카드 한계(24.56GB)를 꽉 채운다.

| 실험 | 배치 | 설정 | peak GPU 메모리 | 결과 |
|---|---|---|---|---|
| bs16 | 16 | 기본(fp32) | — (OOM, 22.28GB alloc) | OOM @ optimizer.step |
| bs8 | 8 | fp32 + expandable_segments | 24.1GB | OOM @ step |
| bs4 | 4 | fp32 + expandable_segments | — (OOM, 22.90GB alloc) | OOM @ step |
| bs8_bf16 | 8 | **load_bf16=True** 패치 | 24.1GB | OOM @ step (22.87GB) |
| bs8_bf16_gc | 8 | bf16 + **gradient_checkpointing=True** 패치 | 24.1GB | OOM @ step (22.87GB) |

- **스텝당 시간: 측정 불가** (어느 설정도 첫 optimizer step을 통과하지 못함).
- **배치 16→8→4 모두 ~22.9GB에서 OOM.** peak가 배치에 거의 무관 → 메모리 지배 요인이 활성값이 아니라 **모델 상주(2B Cosmos backbone + diffusion 헤드)**. 기본 설정도 이미 `tune_llm=False, tune_visual=False`(projector+diffusion 헤드만 학습)인데도 부족.
- **bf16·gc 패치 효과 거의 없음** (24107 → 24085 MiB, ~22MiB 감소). 패치가 컨테이너에 반영된 것은 확인함(bind-mount로 `grep`). `backbone_trainable_params_fp32=True` 등으로 bf16 이득이 상쇄된 것으로 보임.
- NVIDIA 공식 가이드와 일치(배치 64 기준 ~50GB, L40S 48GB도 부족). 단일 24GB는 구조적으로 불가.
- A5000 2장을 합쳐도 래퍼가 `--num_gpus 1` 고정이고 FSDP/모델 병렬 설정이 없어 즉시 활용 불가. 각 장 24GB로는 >24GB 작업세트를 샤딩 없이 못 담음.

**실행 중 발견한 이미지 버그와 우회 (재현용)**

1. **compose `groot-train`의 `uv run`이 dev 그룹을 기본 설치** → dev가 `positronic[scenes]`(robosuite→pynput→evdev)를 끌어오고, **evdev 1.9.3가 이미지의 구버전 커널 헤더로 컴파일 실패**(`KEY_LINK_PHONE` 미정의)로 학습이 시작도 못 함. 학습엔 scenes 불필요.
   - **우회**: entrypoint를 `uv`로 덮어써 `--no-dev` 추가:
     ```bash
     docker compose run --rm --entrypoint uv ... groot-train \
       run --no-dev --python 3.12 python -m positronic.vendors.gr00t.train <args>
     ```
   - 실제 GR00T 학습은 이미지 내장 `/opt/gr00t-venv`로 돌고, `uv run` venv는 얇은 오케스트레이션(train.py)용이라 dev/scenes 없이도 동작.
2. **메모리 패치(참고)**: `/gr00t/gr00t/experiment/launch_finetune.py:120`의 `config.model.load_bf16 = False`와 `config.training.gradient_checkpointing`(기본 False)을 bind-mount로 덮어 True로 바꿔 시험함. → 효과 없었음(위 표).

재현 명령(마지막 패치본):
```bash
cd ~/git/positronic/docker
docker compose run --rm --entrypoint uv \
  -v "$HOME/groot-data:/data" \
  -v "$HOME/groot-data/patch/launch_finetune.py:/gr00t/gr00t/experiment/launch_finetune.py:ro" \
  -e CUDA_VISIBLE_DEVICES=1 -e PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True \
  -e HF_HUB_OFFLINE=1 -e TRANSFORMERS_OFFLINE=1 -e GROOT_PATCH_MISTRAL=1 -e WANDB_MODE=offline \
  groot-train \
  run --no-dev --python 3.12 python -m positronic.vendors.gr00t.train \
  --input_path=/data/datasets/molmo_pick_demos --output_path=/data/checkpoints \
  --exp_name=<name> --batch_size=8 --learning_rate=2e-5 --num_train_steps=200 --save_steps=200
```

환경 준비 상태(이 서버): 변환 데이터 `~/groot-data/datasets/molmo_pick_demos`(10 에피소드), GR00T 가중치 `~/.cache/huggingface`(11GB), 학습 이미지 `positro/gr00t:latest`(26GB), 패치 파일 `~/groot-data/patch/launch_finetune.py` 모두 준비됨.

---

## 2026-11-30 (월): MolmoAct2 num_steps=5로 팀 최고 38.6%(22위), π0.5 소량 파인튜닝 종결, datagen 시연 생성 확보

**한 줄 요약:** π0.5 파인튜닝(시연 10개·혼합 224개)은 로컬 0/20으로 종결. MolmoAct2 추론 튜닝에서 num_steps=5가 보드 38.6%(팀 최고, 22위/59)를 기록했다(노이즈 범위 주의). MolmoSpaces 내장 오라클 datagen으로 성공 시연 186개를 생성해 π0.5 재학습 중.

**GR00T 학습 GPU:** 임계 경로였던 "학습 GPU 결정"을 끝냄. 단일 A5000는 OOM으로 불가하지만, **A5000 2장을 DeepSpeed ZeRO-3로 묶어 GR00T N1.7 파인튜닝 200스텝 완주에 성공**. 본 학습에 클라우드 자비결제 불필요.

**한 일**

- GR00T 학습 파이프라인 전체 검증: 데이터 변환(molmo_pick_demos→lerobot, 10 에피소드) → 가중치 복사(HF 캐시 11GB) → 학습 이미지 pull(`positro/gr00t:latest` 26GB) → 학습 실행 → 체크포인트 저장.
- 단일 A5000: batch 16/8/4 + bf16·gradient checkpointing 패치까지 전부 ~24GB OOM. peak가 배치와 무관 → 모델 상주(2B backbone+diffusion)가 메모리 지배.
- **2× A5000 + DeepSpeed ZeRO-3 성공**: torchrun 2랭크, `deepspeed_stage=3`(기본 2→3이 핵심), bf16, gradient checkpointing, global_batch 8. 200스텝 2분 45초, 양쪽 GPU 피크 ~24GB, 체크포인트 정상 저장.
- 실행 중 이미지 버그 발견·우회 기록: compose `uv run`의 dev 그룹 evdev 빌드 실패 → `--no-dev`; positronic 래퍼 `--num_gpus 1` 고정 → 래퍼 우회 torchrun 직접 실행.
- 상세 결과표·재현 명령·패치 3줄·주의사항은 11-29 「학습 시험 결과」 및 「2× A5000 DeepSpeed ZeRO-3 — 성공」 절 참조.

**결정**

- **학습 GPU = 자체 A5000 2장(ZeRO-3).** 클라우드 자비결제 보류(더 큰 batch·빠른 학습이 필요할 때만 선택적 검토).

**다음 할 일**

- [ ] 제출용 학습 경로 확정: positronic 래퍼(`train.py`)를 2-GPU로 고칠지 vs 래퍼 우회 산출물을 `test_policy_image.sh --gpu`로 검증해 쓸지 (정규화 일관성 주의).
- [x] 11-30 제출 쿼터(하루 2회, 00:00 UTC 초기화) 활용 계획 수립. 11-29은 GR00T·MolmoAct2로 소진함. → MolmoAct2 num_steps=20·5로 2회 사용 (아래 「MolmoAct2 추론 튜닝」)

**2× A5000 DeepSpeed ZeRO-3 — 성공 (2026-11-30, 결정적 결과)**

단일 GPU 불가 판정 후 "2장은 못 쓰나?" 검토 → GR00T 학습 스택이 **DeepSpeed ZeRO(1/2/3)·FSDP 샤딩을 지원**함을 확인(`experiment.py`: `num_gpus>1 and not use_ddp` → DeepSpeed 경로; `use_ddp` 기본 False; `deepspeed_stage` 기본 2). 단순 DDP는 전체 모델을 각 GPU에 복제해 소용없지만, **ZeRO-3는 파라미터·그래디언트·옵티마이저를 두 장에 쪼개** 2×24GB=48GB처럼 쓸 수 있다. → **성공**.

| 항목 | 값 |
|---|---|
| 구성 | 2× A5000, torchrun `--nproc_per_node=2`, **DeepSpeed ZeRO-3**, bf16 로드, gradient checkpointing, global_batch 8 (per-device 4) |
| 결과 | **200/200 스텝 완주, exit 0**, `checkpoint-200` + 병합 safetensors(5.9GB) 정상 저장 |
| 스텝 속도 | 약 1.2~1.6 it/s (200스텝 ≈ **2분 45초**, 시연 10개) |
| GPU 피크 | **GPU0 24043 MiB / GPU1 23955 MiB** (24564 한계에 빠듯) |
| 체크포인트 | checkpoint-200 27GB(옵티마이저 포함) / 최종 모델 5.9GB |

- **핵심: `deepspeed_stage`를 기본 2 → 3으로 바꿔야 함.** stage 2는 파라미터를 복제해 가중치 메모리를 못 줄인다. stage 3가 파라미터까지 샤딩. (positronic 래퍼/FinetuneConfig에 노출 안 돼 있어 `launch_finetune.py` 패치로 설정)
- **런처: positronic 래퍼(`train.py`)는 `--num_gpus 1`을 고정하고 torchrun 없이 단일 프로세스로 실행**하므로 2장을 못 쓴다. 래퍼를 우회해 `launch_finetune.py`를 torchrun 2랭크로 직접 실행하고, dataset은 이미 변환된 로컬 경로를 넘긴다.
- **메모리 여유가 얇음(양쪽 ~24.0GB).** 시연 10개·batch 8에서 겨우 들어갔다. 데이터량은 스텝 메모리에 큰 영향 없지만, batch를 더 키우거나 시퀀스가 길면 OOM 위험. 본 학습은 batch 8(또는 그 이하 + gradient accumulation)로 고정하고 `nvidia-smi` 모니터 권장.
- **분업 수정:** 본 학습도 A5000 2장으로 수행 가능 → 클라우드 자비 결제 불필요. (더 큰 batch/빠른 학습이 필요하면 선택적으로 클라우드 고려)

2× A5000 재현 명령 (래퍼 우회, torchrun 직접 실행):
```bash
cd ~/git/positronic/docker
docker compose run --rm \
  --entrypoint /opt/gr00t-venv/bin/torchrun \
  -w /gr00t \
  -v "$HOME/groot-data:/data" \
  -v "$HOME/groot-data/patch/launch_finetune.py:/gr00t/gr00t/experiment/launch_finetune.py:ro" \
  -e PYTHONPATH=/gr00t -e CUDA_VISIBLE_DEVICES=0,1 \
  -e PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True \
  -e HF_HUB_OFFLINE=1 -e TRANSFORMERS_OFFLINE=1 -e GROOT_PATCH_MISTRAL=1 -e WANDB_MODE=offline \
  groot-train \
  --nproc_per_node=2 --master_port=29501 gr00t/experiment/launch_finetune.py \
  --base-model-path nvidia/GR00T-N1.7-DROID \
  --dataset_path /data/datasets/molmo_pick_demos \
  --video-keys exterior_image_1_left wrist_image_left \
  --embodiment-tag oxe_droid_relative_eef_relative_joint \
  --global-batch-size 8 --output_dir /data/checkpoints/<name> \
  --num_gpus 2 --save_total_limit 9999 \
  --max_steps <steps> --learning_rate 2e-5 --save_steps <n> \
  --override-pretraining-statistics --use-wandb
```
패치 파일(`~/groot-data/patch/launch_finetune.py`)에 적용된 3줄: `config.model.load_bf16 = True`, `config.training.gradient_checkpointing = True`, `config.training.deepspeed_stage = 3`.

> 주의: 위 재현은 래퍼를 우회하므로 정규화·모델 설정(`model_settings.json`/`positronic_normalization.json`) 기록을 건너뛰고 `--override-pretraining-statistics`로 데이터셋 통계를 쓴다. **실제 제출용 학습**은 정규화 일관성을 위해 positronic 래퍼(`train.py`) 경로를 2-GPU로 쓰도록 고치는 편이 안전(train.py의 `command`를 torchrun+`--num_gpus 2`로, launch_finetune 패치로 stage 3). 또는 래퍼 우회 결과물로도 서빙 이미지가 되는지 `test_policy_image.sh --gpu`로 검증 후 결정.

권장 분업

- **A5000 서버:** 로컬 평가, 시연 데이터 생성, 학습 파이프라인 검증, 이미지 빌드와 제출
- **본 학습:** A5000으로 부족하면 Nebius H100(또는 L40S + 작은 배치) 몇 시간 단위 대여, 또는 유료 Colab A100 80GB. 다 쓴 Nebius VM은 반드시 삭제
- Colab은 Docker를 못 돌리므로 로컬 평가와 이미지 빌드에는 쓸 수 없음. 학습에만 쓸 수 있고, 세션 끊김에 대비해 Google Drive에 체크포인트를 저장하고 `--resume`으로 이어서 학습

**다음 할 일 (학습 관련)**

- [x] A5000 배치 16 학습 시험, 위 표 기록 (단일 GPU는 bs16/8/4 + bf16/gc 패치까지 전부 OOM)
- [x] 결과에 따라 학습 GPU 확정 → **단일 A5000 불가, 그러나 A5000 2장 + DeepSpeed ZeRO-3로 자체 학습 가능 확인(200스텝 완주). 클라우드 불필요.**
- [ ] 제출용 학습 경로 확정: positronic 래퍼(`train.py`)를 2-GPU(torchrun+`--num_gpus 2`, launch_finetune 패치 stage 3)로 고칠지, 래퍼 우회 결과물을 `test_policy_image.sh --gpu`로 검증해 쓸지 결정 (정규화 일관성 주의)
- [ ] 소규모 시연 학습 → 체크포인트 → 서빙 이미지 빌드 → `test_policy_image.sh --gpu` → 로컬 strict 평가로 회귀 확인 → 제출. (출발 모델: 11-29 「결정: 출발 모델 = MolmoAct2」. GR00T는 파인튜닝 절차가 공식화돼 파이프라인 검증을 먼저 완료한 상태)
- [ ] 2-GPU 메모리 여유가 얇으므로(양쪽 ~24GB), 더 큰 batch가 필요하면 gradient accumulation 또는 선택적 클라우드 검토

### 11-30 학습 대상 모델 변경: MolmoAct2 → π0.5 (openpi)

**배경:** "MolmoAct2로 시연 데이터 확대·학습" 지시를 받고 확인한 결과, **MolmoAct2는 positronic에서 추론 전용이라 파인튜닝 경로가 없음**(vendor에 `train.py` 없음, README 명시: "inference-only — there is no convert or train step"). 이는 11-28 일지가 유보했던 리스크("MolmoAct2는 파인튜닝 절차를 확인한 뒤 전환 검토")가 확정된 것.

**학습 가능 모델 비교** (채점 완료 baseline, `train.py` 보유: gr00t / openpi / lerobot / dreamzero):

| 모델 | 학습 | Total | MolmoSpaces | RoboLab |
|---|---|---|---|---|
| **π0.5 (openpi)** | ✅ `train.py` + `pi05_positronic_lowmem` 설정 | 34.9% | 26.7% | **43.1%** |
| GR00T N1.7 | ✅ (오늘 2×A5000 검증) | 29.1% | 24.8% | 33.4% |
| MolmoAct2 | ❌ 추론 전용 | 35.1% | 39.0% | 31.2% |

**결정(사용자 승인): 학습 대상 = π0.5 (openpi).**
- 근거: 학습 가능 + 저메모리 설정 존재, Total이 MolmoAct2와 사실상 동률(34.9 vs 35.1)인데 **π0.5의 강점축 RoboLab 최고(43.1%)**. MolmoSpaces 약점을 시연 학습으로 보강하면 두 축 모두 상위 잠재력. MolmoAct2의 보드 우위(MolmoSpaces)는 학습 불가라 추론 설정 조정으로만 가능해 상한이 제한적.
- GR00T 파이프라인 검증 작업은 매몰비용이 아님 — 학습 환경·2GPU ZeRO-3·이미지 버그 우회 지식은 공통. 단 openpi는 JAX 기반이라 변환·stats·학습 경로가 GR00T와 다름(별도 셋업 필요).

**다음 할 일 (π0.5 경로)**

- [x] openpi 파이프라인 셋업: 변환 → stats → 학습 전부 검증 완료 (아래 「openpi π0.5 파이프라인 — 검증 완료」).
- [x] 시연 데이터 확대: *(정정: 같은 날 MolmoSpaces 내장 오라클 datagen을 찾음 — 아래 「시연 생성」 절. 아래 "자동 생성기 없음"은 틀린 판단)* **자동 생성기 없음 확인**(스크립트/오라클 정책 부재, `pick_mini_collect`는 사람 teleop). → 공개 데이터셋 활용만 가능: `sim_pick_place`(214) / `sim_stack_cubes`(317) / `phail.v1_0.ds.teleop`(352). 단 모두 MolmoSpaces pick-mini와 과제 분포가 달라 전이 여부는 미지수. **데이터 확대 방식은 사용자 결정 필요**.
- [ ] 소규모 학습 → 서빙 이미지 빌드 → `test_policy_image.sh --gpu` → 로컬 strict 평가 회귀 확인 → 제출.

### openpi π0.5 파이프라인 — 검증 완료 (2026-11-30)

**결론: π0.5 LoRA 파인튜닝이 단일 A5000 24GB에서 batch 8로 동작. 변환→stats→학습→체크포인트 전 과정 검증 완료.** GR00T보다 가벼워 1장으로 충분(GR00T는 2장 필요).

파이프라인 (compose 서비스, 모두 `CACHE_ROOT` 시드 필요 — 아래 핵심 수정 참조):

| 단계 | 서비스 | 결과 |
|---|---|---|
| 1. 변환 | `lerobot-0_3_3-convert` (`--dataset.codec=@positronic.vendors.openpi.codecs.ee`) | molmo_pick_demos 10개 → lerobot, exit 0 |
| 2. stats | `openpi-stats` | 114개 통계 계산, `assets/pi05_positronic_lowmem/lerobot`, exit 0 |
| 3. 학습 | `openpi-train` (`pi05_positronic_lowmem`, LoRA) | **batch 8, 단일 A5000, 30스텝 완주, 체크포인트 저장, exit 0. GPU0 peak 21989 MiB** |

**메모리 (batch 크기별, 단일 A5000):**
- **batch 32(기본): OOM** — 모델·옵티마이저로 ~22GB 찬 뒤 첫 스텝에서 활성값 11.5GB 할당 실패(RESOURCE_EXHAUSTED).
- **batch 8: 성공** — peak 21989 MiB(24564 한계 내). loss=0.90에서 학습 시작, step 29 체크포인트(params/assets/train_state, 8.9GB).
- 2장(fsdp_devices=2)은 아직 불필요. 더 큰 batch가 필요하면 그때 시도.

**실행 중 발견한 이미지 문제와 핵심 수정 (재현 필수):**

1. **`CACHE_ROOT` 시드 (가장 중요):** compose가 호스트 `~/.local/share/uv`를 `/root/.local/share/uv`로 마운트해 **이미지의 managed Python(cpython-3.11.18)을 가림**. openpi `/.venv`가 3.11.18에 의존하는데 호스트엔 3.11.15만 있어 `/.venv/bin/cmake` 셰뱅이 깨지고 → `uv run`이 ruckig(scikit-build, cmake 필요)를 빌드하다 `//.venv/bin/cmake` 없음으로 실패. **해결:** 이미지의 uv 디렉터리를 별도 CACHE_ROOT로 복사해 시드하고 그걸 마운트.
   ```bash
   mkdir -p ~/openpi-cacheroot/.cache ~/openpi-cacheroot/.aws ~/openpi-cacheroot/.local/share/uv
   cid=$(docker create positro/openpi:latest)
   docker cp "$cid":/root/.local/share/uv/. ~/openpi-cacheroot/.local/share/uv/
   docker cp "$cid":/root/.cache/.            ~/openpi-cacheroot/.cache/   # pi05_base 캐시 보존용
   docker rm "$cid"
   # 이후 모든 openpi compose 명령에 CACHE_ROOT=$HOME/openpi-cacheroot 접두
   ```
2. **wandb:** `-e WANDB_MODE=disabled -e WANDB_DISABLED=true` (없으면 `api_key not configured (no-tty)`로 실패).
3. **LR 스케줄:** 기본 warmup 1000스텝. 짧은 테스트 시 `--num_train_steps`가 warmup보다 작으면 `cosine_decay_schedule decay_steps 음수` 에러. → `--extra_args='["--lr-schedule.warmup-steps=5"]'` 또는 스텝을 warmup보다 크게.
4. **batch:** 기본 32는 A5000 OOM → `--extra_args`에 `"--batch-size=8"`.

**재현 명령 (검증된 학습, 단일 A5000):**
```bash
cd ~/git/positronic/docker
# 1) 변환
CACHE_ROOT=$HOME/openpi-cacheroot docker compose run --rm -v "$HOME/openpi-data:/data" \
  lerobot-0_3_3-convert convert \
  --dataset.dataset=@positronic.cfg.ds.sim.molmo_pick_demos \
  --dataset.codec=@positronic.vendors.openpi.codecs.ee \
  --output_dir=/data/molmo_pick_demos_lerobot
# 2) stats
CACHE_ROOT=$HOME/openpi-cacheroot docker compose run --rm -v "$HOME/openpi-data:/data" \
  openpi-stats --input_path=/data/molmo_pick_demos_lerobot --output_path=/data/openpi_assets
# 3) 학습
CACHE_ROOT=$HOME/openpi-cacheroot docker compose run --rm \
  -v "$HOME/openpi-data:/data" -v "$HOME/openpi-ckpt:/checkpoints" \
  -e CUDA_VISIBLE_DEVICES=0 -e WANDB_MODE=disabled -e WANDB_DISABLED=true \
  openpi-train \
  --input_path=/data/molmo_pick_demos_lerobot --stats_path=/data/openpi_assets/assets/ \
  --output_path=/checkpoints/openpi --exp_name=<name> --num_train_steps=<N> \
  --extra_args='["--batch-size=8","--lr-schedule.warmup-steps=5"]'
```
서빙은 `openpi-server ee --model.checkpoints_dir=/checkpoints/openpi/pi05_positronic_lowmem/<name>/ --pipeline.ee_frame=@positronic.cfg.codecs.gripper_frame` (제출 코덱 정합성은 별도 검토 필요 — 베이스라인 π0.5는 `droid`/`droid_jointpos` 서빙).

환경 준비 상태: 변환 데이터 `~/openpi-data/molmo_pick_demos_lerobot`, stats `~/openpi-data/openpi_assets/assets`, pi05_base 캐시 `~/openpi-cacheroot/.cache/openpi`(12GB), 학습·변환 이미지(`positro/openpi:latest` 17GB, `positro/positronic:latest` 9GB) 모두 준비됨.

**첫 본 학습 + 로컬 평가 결과 (2026-11-30): 0/20 — 회귀. 제출 안 함.**

- 학습: `pick_ontarget_v1`, molmo_pick_demos 10개, `ee` 코덱, batch 8, 단일 A5000, **3000스텝 완주(2시간 2분), loss 0.90→0.009**.
- 로컬 평가: 학습 체크포인트를 `openpi-server ee`(포트 8001, `--pipeline.ee_frame=@positronic.cfg.codecs.gripper_frame`)로 띄우고 `molmo.franka_pick_mini_strict`(20개) 실행. **score 0.000 / 20 (0 unscored)** — 크래시·타임아웃 없이 20개 완주했으나 전부 실패. 베이스라인 π0.5(로컬 strict 0.150, 3/20)보다 **−3건 회귀**.
- 유력 원인: **(1) 10개 과적합** — loss 0.009는 10개 궤적 암기 신호. 20개 평가 장면(다른 물체·집)에 일반화 실패. **(2) 코덱/컨벤션 차이** — 베이스라인은 `droid`/`droid_jointpos` 서빙, 우리는 `ee`. 학습·서빙을 둘 다 바꿔 교란요인이 섞임. 0/20(베이스라인 3/20)은 둘 중 어느 쪽과도 양립.
- 교훈: **자동 시연 생성기 없이 10개만으로는 π0.5 파인튜닝이 오히려 해가 됨.** 데이터 확대가 실제 병목인데 생성기가 없다는 제약이 결정적. 파이프라인·환경은 완전히 검증됐으므로, 데이터·스텝수·코덱 전략을 바꿔 재시도하는 것은 저비용.
- 다음 후보: (a) 과적합 완화(스텝↓ 예 300~500, LR↓) + 공개 대규모셋(`sim_pick_place` 214 등) 혼합, (b) 리플레이로 정책 거동 확인(물체로 접근하는지 vs 엉뚱/그립 반전 → 과적합 대 컨벤션 버그 구분), (c) 전략 재검토 — 생성기가 없으니 실제 최고 모델 MolmoAct2(35.1%, 학습 불가)의 추론 설정 튜닝이 더 나은 단기 레버일 수 있음.

**진단 완료 (2026-11-30): 실패 원인 = 그립 채널 퇴화 (컨벤션 버그 아님).** 평가 에피소드 20개의 기록(parquet) 분석:

- **공간 접근은 작동:** EE 명령 최종 위치가 에피소드마다 다름(std x/y/z ≈ 0.059/0.056/0.037) → 장면에 반응함(순수 암기 아님). EE가 물체 쪽으로 하강(z 0.43→0.23).
- **그리퍼가 거의 안 닫힘(핵심):** `target_grip`/`grip`이 16/20에서 ~0(열림) 고정. 닫힘(1.0) 시도한 4개 중 ep017만 미세 들어올림(0.006). **접촉 20/20, 3cm+ 들어올림 0/20, 유지 0/20** → 물체까지 가서 그리퍼를 안 닫아 못 집음.
- **근본 원인 = 학습 데이터 그립 불균형:** 변환된 lerobot 10개의 action 그립(마지막 차원)이 **열림(<0.2) 95% / 닫힘(>0.8) 3% / 중간 1%, mean 0.04**. 모델이 손실 최소화로 "거의 항상 열림"을 학습 → 파지 순간에도 안 닫음.
- **결론:** 그립 값은 정상 0~1 범위이고 공간 거동도 정상이므로 **단순 그립 반전/프레임 컨벤션 버그가 아님.** 베이스라인 π0.5(droid 서빙, 3/20)는 파지가 됐는데, **10개(그립 95% 열림) 파인튜닝이 사전학습 모델의 파지 능력을 퇴화**시킴. 즉 데이터 병목이 그립 채널을 통해 드러난 것.
- **함의:** 적은 데이터로 π0.5 파인튜닝(LoRA 포함)은 위험. 개선하려면 (1) 그립 가중/이진화·close 이벤트 오버샘플링 등 그립 인지 학습, (2) 더 많고 균형잡힌 데이터(생성기 없음이 제약), 또는 (3) 사전학습 파지능력을 덜 망치는 방식(더 낮은 LR·짧은 스텝·LoRA 랭크↓) 필요. 생성기 부재를 감안하면 MolmoAct2 추론 튜닝이 단기적으로 더 현실적일 수 있음.

**그립 보존 재학습 결과 (2026-11-30): 그립은 복구, 그러나 여전히 0/20 — 2차 문제(파지 정밀도) 확인.**

사용자 선택(①)에 따라 보존적 재학습: `pick_lowlr_v2`, **peak_lr 2.5e-5→5e-6(5배↓), 700스텝**, batch 8, 같은 10개. loss 0.90→0.049(과적합 런 0.009보다 높음=덜 과적합), param_norm 거의 불변(사전학습에서 최소 이탈).

| 지표 | 3000스텝(과적합) | **700스텝(저LR)** |
|---|---|---|
| 그립 닫힘(>0.8) 시도 | 4/20 | **16/20** |
| 3cm+ 들어올림 | 0/20 | 0/20 |
| 로컬 strict 점수 | 0.000 | **0.000** |

- **진단 검증됨:** 저LR 보존 학습이 **그립 퇴화를 되돌림**(닫힘 시도 4→16/20). 즉 과적합이 그립을 망친다는 가설이 맞았고, 보존적 학습으로 그립 거동은 복구됨.
- **그러나 여전히 0/20:** 그리퍼는 닫는데 물체를 못 잡음 → **파지 정밀도/타이밍 부족**이라는 2차 문제. 10개로는 정밀 파지를 못 배움.
- **결론:** 데이터 병목이 확정적으로 binding. π0.5 10개 파인튜닝은 (그립이든 정밀도든) 0/20을 못 넘음. 남은 선택: (a) `sim_pick_place`(214) 등 혼합으로 파지 정밀도 보강(과제 분포 다름 리스크), (b) MolmoAct2 추론 튜닝으로 선회(실제 최고 모델 35.1% 직접 개선). 파이프라인·진단 도구는 완비됐으므로 어느 쪽이든 저비용으로 재개 가능.

**sim_pick_place 혼합 결과 (2026-11-30): 그립 완전 복구, 그러나 여전히 0/20 — 파지 정밀도가 최종 벽.**

- 데이터: `sim_pick_place`(214) 변환(S3 500 에러 1회 → 재시도 성공) → `concat_ds`로 molmo(10)와 합쳐 **224 에피소드** 생성 → stats. **합친 그립 분포 54% 열림 / 44% 닫힘**(molmo 단독 3% 닫힘 → 닫힘 프레임 110→50,733개). 그립 불균형이 데이터 수준에서 해소됨.
- 학습: `pick_combined_v3`, peak_lr 1.5e-5, 3000스텝, batch 8. loss 0.047에서 안정(과적합 안 됨).
- 로컬 strict: **0.000 / 20 (0 unscored).**

3개 π0.5 실험 비교 (로컬 strict 20개):

| 실험 | 데이터 | 그립 닫힘 시도 | 집은뒤 EE 상승 | 물체 들어올림 | 점수 |
|---|---|---|---|---|---|
| 과적합 | molmo 10 | 4/20 | — | 0/20 | 0.000 |
| 저LR 보존 | molmo 10 | 16/20 | — | 0/20 | 0.000 |
| **혼합** | **molmo+spp 224** | **18/20** | **10/20** | **0/20 (최대 0.000m)** | **0.000** |

- **점진적 진단 확정:** (1) 그립 채널 — 혼합 데이터로 **완전 복구**(닫힘 4→18/20). (2) 들어올리는 동작 — **존재함**(집은 뒤 EE가 10/20에서 3cm+ 상승). (3) **그러나 물체 lift 0.000m(전 에피소드)** → 그리퍼가 닫히고 팔을 올려도 **물체가 안 딸려옴 = 파지가 물체에 정확히 안 걸림.**
- **최종 벽 = 파지 정밀도/시각 그라운딩.** 정책이 집기 시퀀스(접근→닫기→들기)는 알지만 그리퍼를 물체에 정확히 위치시키지 못함. sim_pick_place의 파지가 molmo 평가의 특정 물체·장면(held-out)으로 **전이되지 않음**. 10개 온타겟으로는 정밀 그라운딩 학습 불가.
- **π0.5 파인튜닝 경로 종결:** 3개 설정 모두 0/20. 베이스라인 π0.5(사전학습 droid, 로컬 3/20)가 우리 모든 파인튜닝(0/20)보다 나음 → **파인튜닝이 사전학습 일반화를 좁혀 역효과.** 자동 생성기 없는 현 데이터 제약에서 π0.5 파인튜닝으로 molmo pick 개선은 비현실적. **어느 체크포인트도 제출 안 함**(모두 베이스라인 34.9%보다 나쁨).
- **정정(같은 날 후속):** 이 절의 "자동 생성기 없음" 전제는 틀렸다. MolmoSpaces 내장 오라클 datagen이 있다(아래 「시연 생성」 절). "π0.5 경로 종결"은 시연 10개·sim_pick_place 혼합 데이터에 한한 결론이다.
- **환경·파이프라인·진단 자산은 완비.** 향후 더 많은 온타겟 데이터가 생기면 즉시 재개 가능. 단기 권장: MolmoAct2(실제 최고 35.1%) 추론 튜닝으로 선회.

**⚠️ 코덱 정합성 (제출 전 반드시 결정):** 학습을 `ee` 코덱(EE 포즈+절대위치)으로 했는데, 베이스라인 π0.5 제출은 `droid`/`droid_jointpos`(관절) 서빙이었다. RoboLab 리더보드는 `droid_jointpos` 정책을 평가한다(openpi README). 학습 코덱과 서빙 코덱·평가 과제가 맞아야 점수가 나오므로, 제출용 학습의 코덱 선택은 평가 경로에 맞춰 재검토해야 한다.

### MolmoAct2 추론 튜닝 (2026-11-30)

π0.5 파인튜닝 종결 후, 실제 최고 모델 MolmoAct2(보드 35.1%)의 추론 설정을 학습 없이 튜닝. 예제 이미지 `positro/molmoact2-droid:latest`(자체 `.venv`, CACHE_ROOT 불필요)를 GPU0 서빙, 로컬 `molmo.franka_pick_mini_strict`(20개)로 비교. 코덱 파라미터는 `--policy.address.query`로 세션 튜닝(서버 재시작 불필요), `num_steps`는 서버 런치 인자.

| 설정 | 로컬 strict (20개) |
|---|---|
| 기본 (num_steps=10, flip_grip=false, droid_3cam) | **0.200 (4/20)** |
| **num_steps=20** | **0.300 (6/20)** |
| flip_grip=true | 0.000 (0/20) |

- **주의:** 같은 기본 설정이 11-29 로컬 strict(v2 `fcec6e5`)에서는 0.400 (8/20)이었다. 동일 기본 설정의 두 실행에서 성공 건수가 4건 달랐다.
- **flip_grip=true는 역효과** (0/20). 쿼리 적용은 서버 로그로 확인(`?codec.flip_grip=true`). → **기본 그립 convention이 이미 맞음**, README의 "#456 sim grips backwards"는 이 평가엔 해당 없음. flip_grip 레버 제외.
- **num_steps=20은 +2 에피소드**(4→6/20)이나 **20개 기준 ±10%p 노이즈 범위**라 확정 불가. 또한 추론 연산 ~2배 → 보드(RTX PRO 6000 MIG 1/4, 더 느림)에서 15초 제한 초과 위험. **로컬 지연 측정 실패**: `--timing`은 호스트 positronic 툴에 `telemetry` extra가 없어 미동작.
- **한계:** 로컬 20개 평가는 노이즈가 커 추론 튜닝의 작은 개선을 신뢰성 있게 못 가림. 지연도 로컬에서 깔끔히 못 재. 신뢰성 있는 튜닝엔 (a) 보드 제출(실점수+실지연 동시 측정, 하루 2회), 또는 (b) 20 크레딧으로 더 큰 sim 평가 필요.
- **제출한 것 없음.** 기본 num_steps=10은 보드 검증됨(기존 35.1%). num_steps=20은 로컬 개선이 노이즈 범위이고 보드 지연 미확인이라 신중.
- **다음 판단 필요:** num_steps=20을 보드에 1회 제출해 실점수·실지연을 직접 측정할지(타임아웃이면 무득점이나 최종 후보로 안 삼으면 손실 제한), 아니면 크레딧으로 더 큰 평가를 먼저 돌릴지.

**보드 제출: MolmoAct2 num_steps=20 (2026-11-30)**

사용자 승인으로 num_steps=20을 보드 1회 제출(로컬 20개 노이즈+지연을 보드 실측으로 해소 목적).

| 항목 | 값 |
|---|---|
| 베이스 | `positro/molmoact2-droid:latest` (droid_3cam, allenai/MolmoAct2-DROID) |
| 변경 | `CMD ["--model.num_steps=20"]` (기본 10→20). entrypoint 배열 끝 `"--"`가 sh -c의 $0라 CMD가 "$@"로 정상 전달됨(프로세스 cmdline으로 검증) |
| 이미지 | `robertchoi0631/molmoact2-droid-steps20:v1` |
| digest | `sha256:8c966ad23b5b075a60f525bdfda7886ba09e7f6828422bcbb4971d5d528f0d56` |
| transaction key / submission id | `molmoact2-steps20-v1` / `20de0cdcdbe06963` |
| 제출 시각 | 2026-11-30 ~05:30 UTC (오늘 쿼터 2회 중 1회 사용) |
| 상태 | **finished** — Total 33.8% (아래 채점 결과) |
| 로컬 strict 20개 | 0.300 (6/20) vs 기본 0.200 (4/20) — 노이즈 범위 |

- 확인 포인트: (1) Total이 기존 MolmoAct2 35.1%를 넘는가, (2) MolmoSpaces(MolmoAct2의 강점축)가 39%에서 오르는가, (3) **15초 타임아웃으로 무득점 나는가**(num_steps 2배의 보드 지연 검증). 채점 완료 후 기록.
- `positronic eval status --id=20de0cdcdbe06963`로 상태 확인(API 키는 `.env`에서 로드).

**MolmoAct2 추가 레버 로컬 테스트 (2026-11-30, 2차 제출용 탐색)**

| 설정 | 로컬 strict (20개) | 판정 |
|---|---|---|
| num_steps=10 (기본) | 0.200 | 기준 |
| num_steps=20 | 0.300 | 개선(노이즈 범위), 1차 제출됨 |
| flip_grip=true | 0.000 | 역효과, 제외 |
| horizon_sec=0.5 (더 반응적) | 0.150 | 역효과, 제외 |

- `horizon_sec`(청크 재계획 주기)를 0.5로 줄여 더 자주 재관측하게 했으나 **악화**(0.150). full-chunk 실행이 원 설계대로 나음. num_steps와 직교하는 레버지만 도움 안 됨.
- **결론: 도움되는 추론 레버는 num_steps뿐.** flip_grip·horizon_sec 모두 역효과. 2차 제출은 num_steps 변형(타임아웃 헷지로 15, 또는 공격적으로 30)이 최선.

**보드 채점 결과: MolmoAct2 num_steps=20 (2026-11-30, submission 20de0cdcdbe06963)**

`finished`, **타임아웃 없음**(molmo.stage_2 50/50, molmo.lab_v5 55/55, robolab.stage_2 50/50, robolab.lab_v5 55/55 전부 채점). [replay](https://app.positronic.ro/v/7d/xs2cKcqqdC0J2mrmlZVCTg/)

| 평가 키 | num_steps=20 | 기본(num_steps=10) |
|---|---|---|
| molmo.stage_2 | 0.06 | 0.22 |
| molmo.lab_v5 | 0.5273 | 0.545 |
| robolab.stage_2 | 0.2417 | 0.215 |
| robolab.lab_v5 | 0.4909 | 0.40 |
| **MolmoSpaces** | **30.5%** | 39.0% |
| **RoboLab** | **37.2%** | 31.2% |
| **Total** | **33.8%** | **35.1%** |

집계식: 파트=(stage_2×50+lab_v5×55)/105, Total=(Molmo+Robo)/2.

**해석(중요):**
- **타임아웃 없음 → num_steps=20도 보드 15초 제한 내.** 지연 여유는 있음.
- **그러나 Total 33.8% < 기본 35.1% (−1.3%p) — 오히려 악화.** 제출 안 할 후보.
- **축 맞바꿈:** num_steps=20이 **MolmoSpaces를 크게 떨어뜨리고(39→30.5, 특히 표준 stage_2 0.22→0.06)** RoboLab은 올림(31→37).
- **유력 원인 = "추론 중 시뮬 시간 경과" 속도 패널티.** MolmoSpaces 표준 과제는 제한시간이 짧은데(20~45초) num_steps 2배로 추론이 느려져 시간 내 동작 수가 줄어 표준 픽이 급감(0.22→0.06). RoboLab/lab은 시간 여유가 커 품질 향상(더 많은 denoising)의 이득이 드러남.
- **로컬 strict(20개)는 오도:** 로컬은 num_steps=20을 0.300>0.200으로 더 좋게 봤으나, 보드 풀해상도 molmo.stage_2는 반대로 급감. **로컬 20개는 보드 예측에 신뢰 불가** 재확인.
- **추론: 시간제한 표준 과제엔 num_steps를 낮춰 더 빠르게(예 5)** 하면 MolmoSpaces가 오를 수 있음(반대 방향). 단 너무 낮으면 액션 품질 저하 위험. RoboLab과 trade-off.

**보드 제출(2차): MolmoAct2 num_steps=5 (2026-11-30)**

num_steps=20 결과(속도 패널티로 MolmoSpaces 표준픽 급감)의 역가설 검증: num_steps를 낮춰 더 빠르게 하면 시간제한 표준 픽이 더 성공해 MolmoSpaces↑ 기대.

| 항목 | 값 |
|---|---|
| 변경 | `CMD ["--model.num_steps=5"]` (기본 10→5, 2배 빠름) |
| 이미지 | `robertchoi0631/molmoact2-droid-steps5:v1` |
| digest | `sha256:c996c7b59becc5e75c012b0992a13cf0eed5e3b999f0f6f99676c210879860b9` |
| transaction key / submission id | `molmoact2-steps5-v1` / `5809af64ff081c89` |
| 제출 | 2026-11-30 ~07:50 UTC (오늘 쿼터 2/2 소진) |
| 상태 | **finished** — Total 38.6% (아래 채점 결과) |
| 가설 | MolmoSpaces(특히 표준 stage_2 0.22→↑) 상승 → Total > 35.1%? 리스크: 너무 적은 denoising이 액션 품질 저하 → RoboLab trade-off |

- 확인 포인트: molmo.stage_2가 0.22에서 오르는가, Total이 기본 35.1%를 넘는가. 채점 후 기록.
- **결선 관리 메모:** 현재 최신 채점 제출이 num_steps=20(33.8%). 마감(12-13) 전 최선본을 마지막으로 재제출 필요.

**num_steps=20 왜 악화됐나 — 아티팩트 검증 (2026-11-30)**

submission 20de0cdcdbe06963의 molmo.stage_2 result.json(per_task) + policy.log 분석:

- **하드 타임아웃 아님:** policy.log에 timeout/terminate 에러 0건, 제출이 `finished`(종료 아님). 즉 **단일 호출 15초 제한은 안 넘김**(넘었으면 전체 무득점 종료됐을 것).
- **과제유형별 (molmo.stage_2 = 3/50):** 집어서 놓기(Pick&Place) 계열 **0/24 전멸**(DroidMini 0/9, Hard 0/9, Color 0/3, NextTo 0/3), 단순 집기 ~1~2/18, 열기/닫기 ~2/8.
- num_steps=20에서는 집어서 놓기 24건이 모두 실패했고 단순 과제 일부는 성공했다. 짧은 제한 시간(20~45초)이 다단계 과제에 영향을 주었을 가능성이 있다.
- num_steps를 바꾸면 추론 시간과 정책이 출력하는 행동이 함께 달라진다. 두 효과를 구분하려면 동일한 정책 출력 조건에서 지연만 바꾼 대조 실험이 필요하다.
- 이 분석에서는 에피소드별 제한 시간 소진 기록(S3)을 확인하지 않았다.

**보드 채점 결과: MolmoAct2 num_steps=5 (2026-11-30, submission 5809af64ff081c89) — 팀 최고 38.6%**

`finished`, 타임아웃 없음. [status 조회]

| 평가 키 | num_steps=5 | 기본(10) | num_steps=20 |
|---|---|---|---|
| molmo.stage_2 | 0.20 | 0.22 | 0.06 |
| molmo.lab_v5 | 0.5636 | 0.545 | 0.527 |
| robolab.stage_2 | 0.3033 | 0.215 | 0.242 |
| robolab.lab_v5 | 0.4545 | 0.40 | 0.491 |
| **MolmoSpaces** | **39.0%** | 39.0% | 30.5% |
| **RoboLab** | **38.2%** | 31.2% | 37.2% |
| **Total** | **38.6%** | 35.1% | 33.8% |

- **팀 최고 점수: Total 38.6%** — 기존 최고(MolmoAct2 기본 35.1%) 대비 **+3.5%p**, 최고 베이스라인 π0.5 39.2%에 근접. 모든 예제 모델(π0.5 34.9, MolmoAct2 35.1, GR00T 29.1)을 상회.
- **집어서 놓기**는 num_steps=20에서 0/24, num_steps=5에서 5/24였다(Pick&Place DroidMini 2/9, Hard 2/9, NextTo 1/3). molmo.stage_2 전체 성공은 3/50에서 10/50으로 늘었다. 이 차이는 시간 부족 가설과 일치하며, 추론 지연의 기여도는 미확인이다.
- **주의(노이즈):** 기본(10) 대비 +3.5%p는 11-29에 정한 두 제출 차이 표준오차(약 ±4.5%p) 안이다. molmo.stage_2는 기본보다 오르지 않았고(11/50 → 10/50), 상승분은 전부 RoboLab(31.2 → 38.2, num_steps에 비단조)에서 나왔다. "5가 10보다 낫다"는 미확정이며, 같은 이미지 재제출로 분산 확인이 필요하다.
- **MolmoSpaces는 기본과 동급 유지(39.0%)**, RoboLab은 오히려 상승(31.2→38.2). num_steps를 10→5로 낮춰도 MolmoSpaces 품질 손실 없이 RoboLab이 올라 Total 순증.
- RoboLab이 5·20 둘 다 10보다 높음(38.2/37.2 vs 31.2) — 비단조. 기본 10의 RoboLab 측정이 약했거나 비단조 관계. 추가 확인 여지(예: num_steps=3·7 비교).
- **현재 최신 채점본 = num_steps=5 (38.6%), 동시에 팀 최고.** 결선 기준(마감 전 마지막 채점본)으로도 현재 유리. 마감(12-13)까지 이보다 나은 게 없으면 이걸 마지막으로 유지.
- 다음: num_steps 미세조정(3/7)으로 더 올릴지, RoboLab 비단조 확인. 하루 2회 쿼터.

**공개 리더보드 순위 (2026-11-30 09:39 UTC 집계, best_submission 기준)**

OPG **22위 / 59팀, Total 0.386** (MolmoSpaces 0.390 / RoboLab 0.383). num_steps=5(38.6%) 반영됨.

순위 주변:

| 순위 | 팀 | Total | Molmo / Robo |
|---|---|---|---|
| 20 | Metric AI Lab | 0.404 | 0.410 / 0.399 |
| 21 | **pi0.5 (baseline)** | 0.392 | 0.324 / 0.461 |
| **22** | **OPG** | **0.386** | 0.390 / 0.383 |
| 23 | jlamperez | 0.378 | 0.286 / 0.471 |

베이스라인 모델 위치: pi0.5 **21위**(0.392), MolmoAct2 **31위**(0.341), GR00T 46위(0.297), Galaxea 53위(0.188).

- **MolmoAct2 예제 베이스라인(31위, 0.341)을 +4.5%p 추월** — num_steps=5 튜닝 성과가 순위로 확인됨.
- 최고 베이스라인 π0.5(21위, 0.392)에 **−0.6%p**(바로 한 칸 아래). 조금 더 올리면 전 공개 베이스라인 상회.
- 22위 주변이 0.38~0.40에 밀집해 순위 상승폭은 작음(35.1%→23위 ≈ 38.6%→22위).
- **상위권 공통점 = RoboLab 높음**(15~17위 Robo 0.55 전후). 우리 RoboLab(0.383)이 약점 → 다음 레버는 RoboLab 공략이 순위 효율 높음.
- 리더보드 API: `https://platform.positronic.ro/v1/leaderboards.get?leaderboard=competition.sim_stage_2_v5` (tag=competition.phail.ai). 인증 불필요, 공개.

**다음 할 일**
- [ ] 내일 쿼터로 RoboLab 공략 또는 num_steps 미세조정(3/7). 로컬은 보드 예측 불가이므로 보드로만 판단.
- [ ] 결선 관리: 현재 최신 채점본=최고(num_steps=5, 38.6%). 마감(12-13) 전 최선본을 마지막 제출로 유지.

### 시연 생성 가능성 조사 (2026-11-30) — 보통 난이도, 어댑터 수정으로 가능

획기적 순위 상승(파인튜닝) 위한 스크립트 전문가 시연 생성 가능성 조사 결과.

**핵심 걸림돌:** MolmoSpaces/RoboLab 시뮬이 ground-truth 물체 포즈를 **정책에 직접 안 줌**(privileged 신호로 기록만, 롤아웃 중 정책은 못 봄). 지시문→대상물체 매핑도 서버측(`cfg.pickup_obj_name`)에만 존재.

**되는 것:** 커스텀 `Policy` 플러그인(`--policy=`), IK 솔버 `DLSIKSolverWithLimits`(`positronic/drivers/roboarm/ik.py:450`), 그리퍼·관절·CartesianDelta 명령, 에피소드 자동 기록(DatasetWriter)→`to_lerobot convert`.
**막힌 것:** 물체 포즈 런타임 노출(어댑터 수정 필요), 대상물체 식별(서버측 노출 필요), Franka 모션플래너 없음(IK로 수동 작성).

**판정: 보통 난이도.** 우리는 채점이 아니라 **데이터 생성**이므로 로컬 시뮬 코드를 수정해 물체 포즈·대상 식별자를 노출해도 무방 → 걸림돌 우회 가능.

**계획(단계적):** ① 어댑터 수정(물체 포즈 노출) + top-down 집기 스크립트 → ② 가장 단순 과제(FrankaPickDroidMiniBench)로 1일 PoC, 시간당 성공 시연 수 측정 → ③ 되면 확장·파인튜닝(GR00T 2×A5000/π0.5), 안 되면 추론 튜닝으로 20위권 유지.

**관련 파일:** `positronic/simulator/molmo_spaces/{adapter,env}.py`, `positronic/policy/{base,harness}.py`, `positronic/cfg/eval/sim/molmo.py`(`pick_mini_collect`), `positronic/drivers/roboarm/ik.py`.

### 시연 생성 — MolmoSpaces에 오라클 솔버+데이터생성 파이프라인 내장 발견 (2026-11-30, 중대)

인프로세스 구동 조사 중 **MolmoSpaces 패키지(`~/.cache/positronic/molmospaces/src`)가 오라클 솔버와 완전한 데이터 생성 파이프라인을 이미 내장**함을 발견. 처음부터 작성 불필요.

**발견:**
- **오라클 솔버 정책** (`molmo_spaces/policy/solvers/object_manipulation/`): `PickPlannerPolicy`, `PickAndPlacePlannerPolicy`, `PickAndPlaceNextToPlannerPolicy`, `PickAndPlaceColorPlannerPolicy` + cuRobo판. 이들이 **privileged 물체 포즈 + 사전계산 grasp 라이브러리**로 집기/놓기를 계획.
- `PickPlannerPolicy`: `get_pickup_grasps(obj, grasp_libraries)` + `select_grasp_pose(obj.pose)` → pregrasp→grasp→lift 궤적. **base 계보에 cuRobo import 없음 → cuRobo 불필요**(비-cuRobo 솔버).
- **grasp 라이브러리 자산 보유**: `~/molmospaces/assets/grasps`.
- **데이터 생성 파이프라인**: `molmo_spaces/data_generation/{main.py,pipeline.py}` + `config/object_manipulation_datagen_configs.py`(`PickBaseConfig`, `PickTaskSamplerConfig`, `PickPlannerPolicyConfig`). 출력 = **HDF5 궤적**(`trajectories*.h5`, `save_trajectories`).
- **cuRobo 미설치**: cuRobo 기반 플래너(일부 pick-and-place)는 못 씀. 기본 집기는 비-cuRobo로 가능.

**인프로세스 구동법 확인**: `parity_native.py`처럼 `ensure_molmo_venv()` python + `molmo_subprocess_env()`로 `task=JsonEvalTaskSampler(...).sample_task()` 직접 생성 → `task.env.current_robot.kinematics.ik`, `robot_view.base.pose`, `data.xpos[obj_id]`(물체 월드 포즈) 전부 접근. 프레임: EE는 arm-base, 물체는 월드.

**판정 상향: GOOD (처음 추정 MODERATE/HARD보다 쉬움).** 오라클 솔버+datagen 파이프라인이 존재하므로 **① datagen으로 집기 시연 배치 생성 → ② HDF5→lerobot 변환 → ③ GR00T/π0.5 파인튜닝**이 경로. 남은 미지수: datagen exp_config 셋업, HDF5→lerobot 변환 매핑, pick-and-place의 cuRobo 필요 여부.

**다음 할 일(획기적 상승 경로):**
- [ ] `data_generation/main.py`를 pick exp_config로 실행해 소량(예 20 에피소드) HDF5 시연 생성 (PoC: 생성 성공률·속도 측정)
- [ ] HDF5 궤적 포맷 확인 → positronic/lerobot 변환 매핑 작성
- [ ] 변환 시연으로 파인튜닝(기존 파이프라인) → 로컬 strict → 보드

### datagen PoC 성공 — 오라클이 100% 성공 집기 시연 생성 (2026-11-30, 돌파)

MolmoSpaces 내장 데이터 생성 파이프라인을 소량 실행 → **성공**.

- 실행: `FrankaPickDroidDataGenConfig`(오라클 `PickPlannerPolicy`), house_inds=[0,1,2], samples_per_house=4, `save_lerobot=True`, `end_on_success=True`. molmo venv python + `MLSPACES_ASSETS_DIR`+`MUJOCO_GL=egl`. 런처 `~/demo_gen/run_pick_datagen.py`.
- **결과: 성공 8/8 (100%)** — 집 3곳 중 house 2는 유효한 과제를 생성하지 못해 건너뛰었고, 나머지 두 곳에서 각 4건을 실행했다. 에피소드당 ~3-4초(일부 22초). 다양한 물체(atomizer, boiler, tennisracket…)·하우스·시작자세 자동 무작위화. Warp(NVIDIA 모션플래너) CUDA 사용, cuRobo 불필요.
- **출력: LeRobot 포맷 직접 생성**(`house_N/lerobot_batch_1_of_1/{data,videos,meta}`) + HDF5 + mp4. 변환 재롤아웃 불필요.
- **데이터 병목 해소:** 이제 성공·다양 집기 시연을 **무제한 생성 가능**. 획기적 상승(파인튜닝)의 핵심 재료 확보.

**학습 전 남은 과제(포맷 매핑):** 생성 lerobot은 **관절 공간**(`observation.state`[9]=arm7+grip2, `action`[8]=arm7+grip1, 카메라 `observation.images.wrist_camera`/`exo_camera_1`, fps~15), molmo 자체 레이아웃. positronic openpi convert 포맷(`observation.images.left/side`, EE 포즈)과 키가 달라 **학습 경로 선택·매핑 필요**:
- 옵션 A: 관절 액션 → **GR00T**(droid_molmo recipe, 관절 기반; 2×A5000 ZeRO-3 검증됨) 또는 **openpi `droid_jointpos`**(RoboLab 리더보드 코덱, 관절).
- 옵션 B: 오라클 `PickPlannerPolicy`를 **positronic eval 하네스에 `--policy`로 끼워** positronic 포맷으로 기록 → 기존 `to_lerobot convert` 경로 재사용(어댑터에 privileged 노출 필요).

**다음 할 일(로컬 테스트까지):**
- [ ] 대량 생성(수백~수천, num_workers↑로 가속) — pick + pick-and-place
- [ ] 포맷 매핑/학습 경로 확정(GR00T 관절 or openpi droid_jointpos) → 파인튜닝
- [ ] 로컬 strict 평가 → 개선 확인 → 보드

### 로컬 테스트 완주 진행 — datagen 데이터로 π0.5 파인튜닝 (2026-11-30)

datagen 대량 생성 → 변환 → stats → 학습까지 연결(로컬 평가 완주 목표).

- **대량 생성**: `FrankaPickDroidDataGenConfig`, num_workers=4(main 가드 필수), house_inds=range(0,50)×samples_per_house=4 → 수집 목표 200개. 로그에 집계된 rollout 236건 중 **186건 성공(78.8%)**, 다양한 물체 38종. `~/demo_gen/pick_big`. (멀티프로세싱은 `if __name__=='__main__':` 가드 없으면 forkserver 재귀 실패.)
- **변환기** `~/demo_gen/convert_datagen_to_openpi.py`: house별 lerobot 병합 + 카메라 키 리네임(`exo_camera_1`→`observation.images.side`, `wrist_camera`→`left`) + **state 9→8**(arm7+grip0, 중복 grip1 제거) + **action 그립 255→{0,1}**. openpi `LeRobotPositronicDataConfig`가 기대하는 키(`observation.images.side/left`, `observation.state`, `action`, task)와 정합. → 186 ep, 10553 프레임.
- **서빙 코덱** `joints_traj`는 관절 7개와 그립 1개를 상태로 받고 절대 관절과 이진 그립 명령을 출력한다. 상태 차원은 학습 데이터와 일치한다. 다만 변환기는 원시 그립 위치를 그대로 저장하고, 서빙의 `normalize_grip_qpos`는 같은 위치를 0.824033으로 나눈 뒤 [0, 1]로 제한한다. 이 스케일 차이가 집기 성공률에 미치는 영향은 미측정이다.
- **stats 패치**: lerobot 비디오 타임스탬프 tolerance(기본 1e-4)를 fps 15.1515 누적 반올림이 초과 → `data_loader.py`의 `LeRobotDataset(..., tolerance_s=1.0)` bind-mount 패치(`~/openpi-data/patch/data_loader.py`). stats·학습 공통. *(주의: 1.0초는 영상·state 최대 약 15프레임 어긋남을 허용한다. 1프레임 절반(≈0.033초) 수준이나 fps 메타데이터 수정이 안전)*
- **학습 중(진행)**: `datagen_pick_v1`, batch 8, 3000스텝, peak_lr 기본. ~2.5 s/it.
- **다음**: 완료 후 `openpi-server joints_traj`로 서빙 → 로컬 strict 평가(집기)로 datagen 파인튜닝 효과 확인(기존 π0.5 0/20, MolmoAct2 baseline 4/20 대비).

#### 학습 경과와 로컬 평가 대기 (2026-11-30 22:12 KST)

- `datagen_pick_v1` 학습 로그에서 828/3000스텝(27.6%)을 확인했다. 경과 시간은 33분 32초, 처리 속도는 약 2.4초/스텝, 로그의 예상 잔여 시간은 1시간 28분이었다.
- 학습 컨테이너의 종료를 기다리는 후속 프로세스를 확인했다. 학습이 정상 종료되면 최종 체크포인트를 `joints_traj`로 서빙하고, 모델 준비를 확인한 뒤 `molmo.franka_pick_mini_strict` 집기 20건을 실행하도록 설정했다.
- 평가 서버 주소는 `127.0.0.1:8101`, 결과 저장 예정 경로는 `~/evals/datagen_pick_v1/`이다. 기록 시점에는 평가 시작 전으로, 성공률은 미측정이다.

---

## 2026-12-01 (화) π0.5 교정 시연 혼합 모델 Stage 2 제출

**실험** — 교정 시연을 추가하면 MolmoSpaces 집기 성공률이 오르는지 확인했다. 두 모델 모두 `datagen_pick_v1`의 체크포인트 2999에서 200스텝 더 학습했다. 대조군은 오라클 시연 186개, 혼합 모델은 같은 시연 186개와 교정 시연 6개를 사용했다.

### 학습 데이터와 목표 동작

학습 과제는 자연어로 지정한 물체를 Franka 로봇 팔로 집어 들어 유지하는 것이다. 기본 시연은 MolmoSpaces의 내장 집기 플래너가 생성했다. 학습용 집 0~49번에서 집마다 4건을 시도하도록 설정하고 성공 궤적만 보관했다. 기본 데이터에는 38개 지시문, 186개 에피소드, 10,553프레임이 있다. 집은 뒤 다른 곳에 놓기, 문·서랍 열기와 닫기, RoboLab 과제는 이번 추가 학습에 포함하지 않았다.

매 시점의 입력은 지시문(예: `Pick up the vase`), 외부 카메라 영상(`exo_camera_1`), 손목 영상(`wrist_camera`), 팔 관절 위치 7개와 그리퍼 위치 1개다. 모델이 모방할 정답은 플래너가 명령한 팔 관절 목표 위치 7개와 그리퍼 개폐 명령 1개다. 그리퍼 **입력**은 연속 위치이고 **출력**은 이진 명령이다. 원본 행동의 개폐 값 0과 255를 학습용 0과 1로 변환했다.

### 교정 시연 6개를 만든 방법

기본 시연에서는 플래너가 처음부터 팔을 움직인다. 교정 시연에서는 학습된 정책이 먼저 물체에 접근한다. 이렇게 하면 정책이 어긋난 위치에서 그리퍼를 닫으려 할 때, 바로 그 위치에서 플래너가 어떻게 잡기를 마무리하는지 학습할 수 있다.

1. 학습용 집 50~59번에서 정책이 예측한 관절 명령으로 팔을 움직이고, 접근 중에는 그리퍼를 열린 상태로 유지했다.
2. 정책이 처음 닫기 명령을 예측한 시점(예측값 > 0.5)에 그 명령을 실행하기 **전에** 플래너로 제어를 넘겼다. 60스텝까지 닫기 예측이 없으면 강제로 전환하도록 설정했다. 채택된 6건은 모두 32~43스텝 사이에 닫기 예측으로 전환됐다.
3. 전환 이후의 영상·관절 상태와 플래너의 정답 행동만 기록했다. 시뮬레이터의 집기 유지 조건을 1초 이상 연속 충족한 궤적만 포함했다. 정책이 접근하며 직접 실행한 동작과 교정에 실패한 궤적은 학습 표본에서 제외했다. 정책 상태에 전문가 행동을 붙이는 방식을 한 차례 적용했다.

| 집 번호 | 지시 대상 | 플래너 전환 스텝 | 채택한 교정 프레임 |
| ---: | --- | ---: | ---: |
| 51 | 리모컨 | 41 | 56 |
| 52 | 꽃병 | 32 | 51 |
| 53 | 병 | 38 | 61 |
| 55 | 그릇 | 36 | 84 |
| 57 | 와인병 | 39 | 54 |
| 59 | 냄비 | 43 | 58 |

6개 시연은 총 364프레임이다. 혼합 데이터는 192개 에피소드, 10,917프레임으로, 교정 구간이 전체 프레임의 약 3.3%를 차지한다. 지시문 수는 38개로 같고, 기존 집기 과제에 새로운 접근 상태와 후속 동작을 추가했다.

### 파인튜닝 설정과 제출 시 입력 처리

| 설정 | 대조군과 혼합 모델에 공통으로 적용한 값 |
| --- | --- |
| 시작 가중치 | 기본 시연으로 3,000스텝 학습한 π0.5 모델 `datagen_pick_v1/2999/params` |
| 추가 학습 | openpi `pi05_positronic_lowmem`, 각 200스텝, 배치 8, 시드 42 |
| 학습률 | 워밍업 20스텝, 최고 학습률 `1e-5`, 감쇠 목표값 `1e-6` |
| 정규화 통계 | 양쪽 모두 기본 데이터의 `datagen_pick_assets/assets` 사용 |
| 최종 체크포인트 | 대조군 `recovery_control_v1_200/199`, 혼합 모델 `recovery_mixed_v1_200/199` |

두 모델을 같은 가중치에서 각각 출발시켜, 200스텝을 더 학습한 효과와 교정 시연을 추가한 효과를 구분할 수 있게 했다. 제출에는 혼합 모델을 사용했다.

그리퍼 스케일은 **서빙 쪽에서** 맞췄다. 기본 시연과 교정 시연 모두 관측값에 원시 그리퍼 위치를 저장한다. 대회 코덱은 이 위치를 0.824033으로 나누고 [0, 1] 범위로 제한하므로, 제출 서버는 추론 직전 8번째 상태값에 0.824033을 곱해 학습 때의 단위로 환산한다. 이 처리는 행동의 개폐 명령에는 적용하지 않는다. 영상은 제출 코덱의 두 번째 외부 카메라 슬롯을 사용했다. 로컬 비교에서는 이 슬롯이 왼쪽 어깨가 되도록 시드를 고정했으므로 오른쪽 어깨 시점에서의 성공률은 이 비교로 확인할 수 없다.

### 로컬 평가 결과

| 로컬 MolmoSpaces 집기 평가 | 대조군 strict 성공 | 혼합 모델 strict 성공 | 대조군 물체 접촉 | 혼합 모델 물체 접촉 |
| --- | ---: | ---: | ---: | ---: |
| 1차 20건 | 0/20 | 3/20 | 3/20 | 7/20 |
| 1차와 겹치지 않는 추가 20건 | 1/20 | 1/20 | 3/20 | 5/20 |

혼합 모델은 두 평가에서 모두 물체에 더 자주 접촉했다. 1차에서 관찰된 성공률 차이는 추가 20건에서 재현되지 않아, 교정 시연이 집기 성공률을 높였는지는 아직 불확실하다.

**제출** — 혼합 모델의 체크포인트 `recovery_mixed_v1_200/199`를 제출했다. Docker Hub에서 받은 이미지로 공식 오프라인 GPU 테스트를 실행해 25초 만에 서버 응답을 확인했다.

- 이미지 `robertchoi0631/pi05-droid:recovery-mixed-200-v1b`
- Digest `sha256:a5d7285da1ec925374fbee094cd21186da1c585c91276f6fbc98a7136e60c12f`
- 평가 `competition.sim_stage_2_v5` · transaction key `opg-recovery-mixed-200-v1` · 제출 ID `414c7055ac108cff`
- 12월 1일 09:00:13 KST 접수. 09:09 KST 조회 기준 평가 대기(`pending`), 대기열 5번째. 공식 점수는 아직 없다.

### 닫기 직전 같은 상태에서 π0.5와 플래너 비교

제출한 혼합 체크포인트 `recovery_mixed_v1_200/199`로 MolmoSpaces 학습용 집 60~69번에서 한 장면씩 실행했다. 기존 교정 시연 수집에 쓴 집은 50~59번이었다. 각 장면에서 정책의 첫 닫기 예측 직전까지의 명령을 저장했다. 한 실행에서는 예측한 닫기 명령부터 정책을 계속 실행했고, 다른 실행에서는 같은 시드로 장면과 접근 동작을 재현한 뒤 플래너로 전환했다. 10쌍 모두 분기 직전 MuJoCo 전체 적분 상태와 모델 입력 관절값이 정확히 일치했다. 외부·손목 영상은 렌더링 반올림 차이를 별도 확인했다.

성공 조건은 처음보다 3cm 이상 올라간 물체가 로봇에 닿고 주변 지지를 받지 않는 상태를 연속 1초 유지하는 것이다. 두 실행 모두 접근 구간을 포함해 최대 250스텝을 허용했다. 분기 후 정책은 2/10건에서 접촉하고 0/10건에서 성공했다. 플래너는 5/10건에서 동작을 시작했고 그 5건 모두 접촉했으며, 전체 10건 중 3건에서 성공했다. 나머지 5건에서는 실행 가능한 잡기 자세를 구하지 못했다.

| 정책 실패·플래너 성공 장면 | 닫기 예측 스텝 | 정책 최대 상승 | 플래너 최대 상승 | 연속 유지 | 교정 프레임 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 63번 뒤집개 | 29 | 0.000cm | 8.47cm | 1.056초 | 63 |
| 68번 열쇠고리 | 43 | 0.019cm | 7.15cm | 1.056초 | 54 |
| 69번 그릇 | 33 | <0.001cm | 7.65cm | 1.056초 | 50 |

플래너가 성공한 세 장면에서는 정책이 분기 후 한 번도 대상에 닿지 않았다. 정책이 접촉한 64번 그릇과 66번 책에서는 플래너도 성공하지 못했다. 이번에 확보한 167프레임은 닫기 직전 접근 오차를 교정할 후보이며, 접촉 후 들어 올리지 못하는 문제에 대한 성공 시연은 추가로 필요하다. 학습용 장면에서 수집한 비교이므로 일반화 성능과 공식 점수는 이 결과로 추정하지 않는다.

실험 머신의 `~/demo_gen/paired_close_v1/results.csv`에 10쌍의 측정값을 저장했다. 각 `house-*/fork.npz`에는 분기 상태와 당시 모델의 예측이, 성공한 세 장면의 `correction.npz`에는 두 시점 영상·관절 상태·전문가 행동이 있다. 저장한 교정 데이터의 프레임 수와 첫 관절 상태를 대조했다. 이 데이터는 이번 제출 모델 학습 이후에 수집했다.

### 접촉 후 들어 올리지 못한 경우의 교정과 2차 대조 실험

학습용 집 70~99번에서 제출한 π0.5를 실행했다. 첫 접촉 뒤 8스텝 이상 지난 시점에 물체 상승이 3cm 미만이면 분기했다. 30개 장면 중 8개가 조건을 충족했다. 그대로 실행했을 때 2개는 스스로 성공했고, 6개는 실패했다. 이 6개 중 동일한 물리 상태에서 플래너가 복구해 1초 유지한 3개를 채택했다. 처음부터 개입한 플래너가 잡기 자세를 찾기 어려운 경우에는 최근 접근 동작을 역순으로 따라가며 그리퍼를 열고 재접근하는 방법도 시험했다.

| 집 | 대상 | 정책 최대 상승 | 교정 최대 상승 | 교정 프레임 | 교정 동작 |
| ---: | --- | ---: | ---: | ---: | --- |
| 78 | 머그컵 | 0.46cm | 8.40cm | 144 | 플래너로 전환 |
| 89 | 달걀 | 0.00cm | 6.74cm | 70 | 그리퍼를 열고 후퇴한 뒤 재접근 |
| 92 | 그릇 | 1.32cm | 8.59cm | 20 | 플래너로 전환 |

기존 192개 시연·10,917프레임을 대조군으로 삼았다. 실험군에는 닫기 직전 교정 3개(167프레임)와 이번 접촉 후 교정 3개(234프레임)를 더해 **198개 시연·11,318프레임**을 구성했다. 두 모델은 제출 체크포인트 `recovery_mixed_v1_200/199`에서 시작해 배치 8, 시드 42로 200스텝씩 학습한다. 검증은 학습에 쓰지 않은 검증용 집 12곳에서 각각 한 에피소드를 골라 양쪽 어깨 시점에서 수행한다. 두 모델의 비교에는 동일한 장면과 시드를 사용한다. 주요 지표는 3cm 이상 들어 1초 유지한 성공 건수다.

**2차 검증 결과** — 두 모델 모두 200스텝 학습을 완료했다. 왼쪽과 오른쪽 어깨를 각각 사용해 같은 12개 장면을 평가했다. 대조군과 교정 모델은 왼쪽에서 각각 1/12(57번 분무기), 오른쪽에서 각각 1/12(58번 그릇)에 성공했다. **성공한 장면까지 동일했다.** 접촉 건수는 왼쪽에서 7→7, 오른쪽에서 6→7이었다. 12개 장면을 두 시점에서 반복했으므로 모델당 24회 실행이다. 교정 모델의 성공 증가를 확인하지 못해 보드 제출 후보에서 제외했다. 장면별 결과는 실험 머신의 `~/demo_gen/contact_round2/validation.csv`에 보관했다.

### 1차 제출 최종 성적과 재제출

제출 `414c7055ac108cff`의 210개 에피소드가 모두 채점됐다. 공식 항목 점수의 에피소드 수 가중 평균은 **Total 3.45%**다. 이전 팀 최고 MolmoAct2 `num_steps=5`의 38.65%와 35.20%p 차이다.

| 평가 항목 | 이번 π0.5 | 이전 MolmoAct2 |
| --- | ---: | ---: |
| MolmoSpaces 표준 | 2.00% (1/50) | 20.00% (10/50) |
| MolmoSpaces lab | 3.64% (2/55) | 56.36% (31/55) |
| RoboLab 표준 | 8.50% (완전 성공 1/50) | 30.33% (완전 성공 8/50) |
| RoboLab lab | 0% (0/55) | 45.45% (25/55) |

MolmoSpaces 표준에서 이번 π0.5와 기존 MolmoAct2의 성공 건수는 단순 집기 1/18 대 3/18, 집어서 놓기 0/24 대 5/24, 열기·닫기 0/8 대 2/8이었다. 이번 학습의 대상이었던 단순 집기에서도 성공 건수가 늘지 않았다. RoboLab 표준의 8.50%에는 부분 점수가 포함되며, 유일하게 끝까지 성공한 과제는 루빅스 큐브 더미에서 큐브를 분리하는 `UnstackRubiksCubeTask`였다.

두 lab을 합치면 성공 수가 56/110에서 2/110으로 줄었다. 54건의 차이는 전체 210개 에피소드 기준 **25.71%p**로, Total 격차 35.20%p의 약 **73%**에 해당한다. MolmoSpaces lab에서 성공한 두 과제는 그릇에서 바나나 꺼내기와 서랍에서 스펀지 꺼내기였다. [1차 제출 리플레이](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=414c7055ac108cff)

**다음 비교 실험** — 11월 28일 기본 π0.5의 Total은 34.9%였다. 이번 제출에서는 가중치, 그리퍼 관측값의 스케일, 외부 카메라 슬롯이 함께 바뀌었다. 먼저 기본 체크포인트와 학습 체크포인트를 같은 서빙 코드·장면·시드로 평가한다. 집기와 lab 과제를 모두 포함하고, 이어서 가중치를 고정한 채 그리퍼 변환과 카메라 슬롯을 하나씩 바꿔 각 변경의 영향을 측정한다.

### 2차 제출 최종 성적 · MolmoAct2 동일 이미지 재평가

12월 1일 제출 `718e008d3077e0a9`의 210개 에피소드가 모두 채점됐다. 11월 30일 제출 `5809af64ff081c89`와 같은 MolmoAct2 `num_steps=5` 이미지(digest `sha256:c996c7b59becc5e75c012b0992a13cf0eed5e3b999f0f6f99676c210879860b9`)를 사용했다. [2차 제출 리플레이](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=718e008d3077e0a9)

| 평가 항목 | 11월 30일 | 12월 1일 2차 | 변화 |
|---|---:|---:|---:|
| MolmoSpaces 표준 | 20.00% (10/50) | 22.00% (11/50) | +2.00%p |
| MolmoSpaces lab | 56.36% (31/55) | 61.82% (34/55) | +5.45%p |
| RoboLab 표준 (부분 점수 포함) | 30.33% | 24.99% | −5.33%p |
| RoboLab lab | 45.45% (25/55) | 41.82% (23/55) | −3.64%p |
| **Total** | **38.65%** | **38.33%** | **−0.32%p** |

변화량은 반올림 전 점수로 계산했다. MolmoSpaces에서 4건 더 성공했지만 RoboLab 두 항목의 하락으로 Total은 소폭 낮아졌다. 동일 이미지가 두 번 모두 38%대를 기록했다. 두 번의 관측만으로 일반적인 점수 변동 폭을 추정하기는 어렵다.

12월 1일 14:41 KST 공식 리더보드에서 OPG는 **60개 항목 중 24위**였다. 순위에 반영된 제출은 11월 30일의 `5809af64ff081c89`(38.65%)다. [공식 리더보드](https://platform.positronic.ro/v1/leaderboards.get?leaderboard=competition.sim_stage_2_v5)

---

## 2026-12-02 (수) MolmoBot의 놓기 지시를 새 장면 36개에서 검증

MolmoSpaces의 공개 Franka Pick-and-Place DroidMini는 지시문에 물체를 집으라고만 쓰인 장면에서도 놓기까지 채점한다. 기존에 시험한 장면을 제외하고 놓기 24개와 단순 집기 12개를 선정했다. 각 과제의 절반은 오른쪽 어깨, 절반은 왼쪽 어깨를 첫 외부 카메라로 사용했다. 각 장면은 두 정책에서 같은 지시문, 카메라 순서, 초기 관절 위치와 물체 위치로 실행했고, 놓기는 받침 위치도 대조했다. 추론 시간을 포함한 로컬 `strict_v1` 판정을 사용했다.

| 과제 | MolmoBot 원래 지시 | 같은 모델에 놓기 지시 추가 | 수정 모델만 성공 | 원래 모델만 성공 |
| --- | ---: | ---: | ---: | ---: |
| 집어서 놓기 | 0/24 | 14/24 | 14 | 0 |
| 단순 집기 | 10/12 | 10/12 | 1 | 1 |

수정한 지시는 원래 문장의 끝에 “and place it in or on the target receptacle.”를 덧붙인다. 정책에는 받침 이름이나 채점용 과제 종류를 주지 않았다. 두 조건 모두 같은 MolmoBot-DROID 가중치와 그리퍼 해제 시점 처리 방식을 사용했다. 추가 학습은 0스텝이다. 미리 정한 놓기 검정에서 양측 정확 McNemar p=0.000122였고 오른쪽과 왼쪽이 각각 7/12였다. 단순 집기는 한 장면씩 성공과 실패가 서로 바뀌었다. 표본 12개로 일반적인 집기 성능의 동등성을 판정할 수는 없다.

단순 집기 장면 695는 시작 위치가 오른쪽 카메라에 가려진다는 이유로 시뮬레이터가 실행 전에 거부했다. 공식 제외 목록을 적용해 같은 난수 순서의 다음 유효 장면 571을 세 비교 조건에 공통으로 사용했다. 원래 지시의 단순 집기 마지막 묶음은 실행 종료 후 요약 로그가 덮여, 원본 장면별 채점 기록 6개와 정책 호출 기록으로 검증했다. 실험 서버의 `~/demo_gen/molmobot_pilot/paired_scale_v1/`에 최초·수정 장면 목록과 장면별 비교 결과를 보관했다.

### 기존 제출 모델과 제출용 이미지 비교

| 같은 36개 장면 | 놓기 | 단순 집기 | 합계 |
| --- | ---: | ---: | ---: |
| 기존 공식 최고점 이미지 MolmoAct2, 5스텝 | 0/24 | 3/12 | 3/36 |
| 수정 지시 MolmoBot 단독 실행 | 14/24 | 10/12 | 24/36 |
| 제출용 이미지, 수정 지시 MolmoBot과 기존 MolmoAct2 결합 | 12/24 | 9/12 | 21/36 |

제출용 이미지는 단순한 집기 지시에 MolmoBot을 사용하고, 명시적인 복합 지시 등에는 기존 MolmoAct2를 사용한다. 제출용 이미지의 놓기 성공은 좌우 각각 6/12였으며, 기존 제출 모델과의 대응 비교에서 놓기 12승 0패(양측 정확 p=0.000488), 단순 집기 7승 1패(p=0.0703)였다. 별도로 목적지를 명시한 Hard 장면 4개에서는 기존 제출 모델의 앞선 기록이 1/4, 결합 이미지가 0/4였다. 이 작은 묶음에서는 일반적인 성능 차이를 추정하기 어렵다.

두 모델을 함께 올린 첫 이미지는 추론 시 GPU 메모리가 부족했다. 최종 이미지는 MolmoBot의 토큰 임베딩을 CPU에 두고 필요한 행만 GPU로 가져오며, 행동 헤드가 사용하지 않는 언어 출력 계산을 생략했다. 단일 시점과 이전 프레임을 포함한 합성 입력 두 건에서 수정 전후 행동 배열이 정확히 같았다. 네트워크 외부 접속을 차단한 RTX A5000 24GB에서 최종 이미지가 총 40건을 모두 채점했다. 12개 동시 세션에서 두 번씩 호출한 별도 시험의 최장 응답은 4.105초였다.

**제출 보류.** 제출용 이미지가 단독 실행의 24/36에 못 미쳤고, 단순 집기에서도 1건 줄었다. 어느 실행 차이가 세 장면의 순감소를 일으켰는지는 미확인이다. RoboLab과 전체 대회 점수는 이번 로컬 평가에 포함하지 않았다. 최종 로컬 이미지 ID는 `sha256:046fbb73249d3c05b7e8a33662a674b2d31378198d299a620e40df277881f111`이다.

---

## 2026-12-03 (목) 단독 실행과 제출 이미지의 행동 차이를 재현

전날 MolmoBot 단독 실행만 성공한 세 장면과 카메라 시점이 같은 대조 장면 세 개를 다시 실행했다. 모델과 평가 규칙은 그대로 두고 각 정책이 실제 받은 첫 외부·손목 영상과 관절·그리퍼 상태를 저장했다. 단독 실행은 5/6, 제출용 이미지는 4/6이었다. 기존에 제출용 이미지가 실패한 국자와 종이타월 놓기는 이번에 모두 성공했고, 주방 뒤집개 집기는 다시 실패했다. 결과를 보고 선정한 여섯 장면이므로 일반화 점수에 합산하지 않는다.

여섯 장면에서 두 실행의 첫 관절·그리퍼 입력은 정확히 같았다. 네 장면은 카메라 픽셀이 조금씩 달랐고, 두 장면은 영상도 같았다. 실제 입력 12개를 두 실행 환경에 교차 입력하자 같은 입력의 첫 행동 묶음은 12개 모두 정확히 같았고, 저장된 첫 관절 명령도 모두 재현했다. 뒤집개 장면에서는 첫 손목 영상의 약 0.013% 픽셀이 달랐고, 이 차이만으로 첫 관절 명령에 최대 0.00389라디안의 차이가 났다. 최종 파지 실패 원인을 첫 프레임 하나로 단정할 수는 없다. 별도로 재구성한 접근·파지 전후 입력까지 포함한 아홉 건에서도 같은 입력에 대한 두 실행 환경의 출력이 일치했다. 실험 원본은 `~/demo_gen/molmobot_pilot/paired_scale_v1/replay_gap/`에 보관했다.

### 새 36개 장면 선발과 오라클 교정 학습

이전에 평가한 집을 제외하고 놓기 24개와 단순 집기 12개를 고정했다. 카메라 시점별 절반씩 실행하고 장면, 초기 관절·물체 위치와 놓기 받침 위치를 대조했다. 새 장면에서 MolmoBot 단독과 제출용 v2 모두 놓기 16/24, 집기 7/12였다. 놓기는 한 장면씩 승패가 바뀌었고 집기는 열두 장면 모두 판정이 일치했다. 앞선 36개를 포함하면 단독은 놓기 30/48·집기 17/24(총 47/72), v2는 28/48·16/24(44/72)로 제출 기준에 미달했다. RoboLab 예시 지시 6개를 이미지에서 검사해 5개는 MolmoAct2, 주전자 단순 집기 1개는 MolmoBot으로 전달됨을 확인했다. 목적지가 명시된 Hard 지시 4개는 모두 MolmoAct2로 전달됐다. RoboLab 시뮬레이터 수행 점수는 측정하지 않았다.

기존에 수집한 오라클 교정 시연 중 닫기 동작이 있는 11개 집을 사용했다. 학습 9개 집(55개 행동 창), 별도 검증 2개 집(12개 행동 창)으로 나눴고, 닫기 명령이 없는 집 1개는 제외했다. 각 창은 16스텝이며, 그리퍼 상태는 원시 위치, 오라클 개폐 명령은 0 또는 255로 맞춰 체크포인트의 정규화를 적용했다. 가중치와 편향 중 행동 헤드 최종 투영의 팔 관절 7개 출력에 해당하는 5,383개 값만 Adam 80스텝(학습률 0.000015) 갱신했다. 실행 때는 그리퍼 위치가 0.20 미만일 때 교정값을 적용했다. 검증용 흐름 속도 예측 MSE는 0.04578에서 0.04476으로 감소했다.

동일한 개발용 12개 장면을 v2와 교정 이미지로 각각 실행해 모두 채점했다. 단순 집기는 v2 4/6, 교정 2/6으로 두 건을 잃고 새 성공은 없었다. 놓기는 양쪽 모두 3/6이었다. 개발 기준인 집기 성공 증가와 놓기 유지 중 집기 기준에 미달했다. 두 후보 모두 공식 제출하지 않았고 대규모 학습으로 확대하지 않았다. 다음 후보용 독립 36개 장면은 실행하지 않았다. 서버 원본은 `~/demo_gen/molmobot_pilot/paired_scale_v1/fresh_compare/results.json`, `grasp_pilot/training.json`, `grasp_pilot/dev/results.json`에 있다.

### 12월 2일 공지를 반영한 로컬 평가

공지에 따라 관측 전송 직전부터 응답 수신까지 **15초**를 적용하고 추론 중 경과 시간도 채점에 포함했다. 실험 서버에 설치된 Positronic 0.4.12 클라이언트의 기본 제한은 180초여서 실행 인자에 15초를 명시했다. MolmoSpaces는 `67acef9`였다. 후보와 대조군은 같은 규칙과 시드에서 다시 평가했다. 복제본마다 GPU 슬라이스 하나와 최대 12세션을 사용하며, 같은 제출의 에피소드가 여러 복제본으로 분산될 수 있다. 표준·lab·RoboLab은 구분해서 기록한다. lab에서 그리퍼가 약 0.90에 닫히는 변경과 용기가 3 cm를 초과해 들리면 실패하는 변경은 표준 Mini 과제의 판정에 이식하지 않았다. [변경 시각과 로컬 평가 기준](2026-12-02-simulator-updates.md) · [주최 측 공지](https://competition.phail.ai/updates)

기존 공식 최고 모델인 MolmoAct2-DROID 5스텝에도 같은 계열의 놓기 지시를 적용해 추가 학습 없이 비교했다. 15초 제한을 명시하기 전의 부분 실행은 제외했다. 새 기준으로 동일한 개발 장면 12개에서 원본과 후보를 각각 실행해 24건을 모두 채점했다.

| MolmoAct2 개발 평가 | 단순 집기 | 집어서 놓기 |
|---|---:|---:|
| 기존 5스텝 이미지 | 0/6 | 0/6 |
| 단순 집기 지시에 놓기 문구를 추가한 이미지 | 1/6 | 1/6 |

목표였던 집기 4/6 및 놓기 3/6에 미달해 이 MolmoAct2 후보는 제출하지 않았다. 동일 후보의 독립 복제본 2개에 각각 12세션을 열고 합성 관측으로 2회씩 호출했다. 48건 모두 응답했고 관측 전송부터 응답 수신까지 최장 3.712초였다. 이 부하 측정은 로컬 A5000 결과다.

### MolmoBot-DROID 단독 정책 Stage 2 공식 제출

사용자 요청으로 **MolmoBot-DROID 단독 실행**을 선택했다. MolmoSpaces 표준 Mini 두 묶음의 합계는 놓기 30/48, 단순 집기 17/24, 총 47/72(65.3%)였다. 이 수치는 15초 제한을 명시하기 전의 로컬 기록이며, RoboLab과 lab 점수를 포함하지 않는다. 공식 보드의 기존 팀 최고점 38.65%는 별개의 모델인 MolmoAct2-DROID 5스텝의 Stage 2 성적이다.

선택한 정책은 모든 지시를 MolmoBot으로 처리한다. `pick up `으로 시작하고 내부에 ` place `가 없는 지시에만 범용 놓기 문구를 추가한다. 첫 외부 카메라와 손목 영상을 사용하고 각 세션의 이전 프레임과 추론 순번을 분리한다. 원래 실험과 같은 그리퍼 입력 스케일 및 예측 해제 시점 처리 방식을 적용했다. 오라클 교정 학습의 80스텝 가중치와 혼합 모델의 MolmoAct2 분기는 사용하지 않았다. 원본 1,367개 텐서를 추론 정밀도(bfloat16)로 변환해 패키징할 가중치와 전수 대조했다.

제출 이미지로 실제 관측 12건을 재생했다. 12건 모두 원래 단독 실행과 예측 동작 시퀀스가 비트 단위로 일치했다. 로컬 RTX A5000 두 장에서 독립 복제본 두 개에 각각 12세션을 동시에 열고 두 차례 호출했다. 총 48건 모두 15초 안에 응답했고, 관측 전송부터 응답 수신까지 최장 4.799초였다. 패키징 후 검증 범위는 관측 재생과 동시 호출이며, 72개 에피소드 전체 재평가는 수행하지 않았다.

12월 3일 08:17 KST에 `competition.sim_stage_2_v5`로 제출했다. 제출 ID는 **`35e5880f40dc13b4`**다. 이미지는 `docker.io/robertchoi0631/molmoact2-droid-steps5:molmobot-solo47-v1`이고, 제출 시 레지스트리 다이제스트 `sha256:220232df7c251d2ce7dc68f7f66f222a0d28ee0266f0e47d6311938cf39a5f23`로 고정했다. 08:18 KST 조회 기준 대기열 2번째였으며 MolmoSpaces와 RoboLab의 표준·lab 평가 네 건 모두 대기 중이었다.

### Devin 제안: 학습 없는 개선 알고리즘 (12-03 검토)

12-01~12-03 기록을 검토하고 받은 제안이다. 아래 수치는 이 일지의 기존 기록이고, 제안의 효과는 아직 측정하지 않았다.

**검토에서 나온 판단**

- MolmoBot 단독 제출 `35e5880f40dc13b4`는 RoboLab과 lab을 로컬에서 측정하지 않았다. 12-01 π0.5 제출(3.45%)에서는 lab 붕괴(56/110 → 2/110)가 Total 하락의 약 73%였다. 채점 후 네 항목을 모두 확인하고 아래 제안 1의 배정에 반영한다.
- 효과가 확인된 개입은 지시문 수정이다(놓기 0/24 → 14/24, 추가 학습 0스텝). 학습 개입(π0.5 교정 혼합, 행동 헤드 80스텝 교정)은 모두 성적을 낮췄다.
- 12-03 재현 실험에서 영상 픽셀 0.013% 차이로 행동이 달라졌다. 단독 47/72와 결합 이미지 44/72의 차이는 실행 간 변동일 가능성이 크다.

**제안 1 — 시뮬레이터와 지시 유형에 따른 모델·지시문 선택 (학습 없음)**

- 1단계에서 시뮬레이터를 구분한다. 현재는 descriptor(`remote.molmo_spaces.droid` / `remote.robolab.droid`)를 쓸 수 있다. 빈 문자열로 바꾸는 변경이 준비돼 있으므로 카메라 키·해상도·상태 범위에 기반한 예비 분류기를 함께 둔다.
- 2단계에서 지시 유형(단순 집기, 목적지가 있는 놓기, 열기/닫기, lab식 "Move … to the left")별로 모델과 지시문 수정 규칙을 고른다.
- 현재 기록 기준 배정 후보: MolmoSpaces 표준 = MolmoBot(+놓기 문구), MolmoSpaces lab = MolmoAct2(56~62%), RoboLab = π0.5(43~46%) 또는 MolmoAct2. MolmoBot의 lab·RoboLab 값은 `35e5880f40dc13b4` 결과로 채운다.
- 메모리는 기존의 토큰 임베딩 CPU 배치 방식을 재사용한다.

**제안 2 — 파지 실패 감지와 재시도 (학습 없음, 정책과 무관)**

- 닫기 명령 뒤 그리퍼 위치가 완전 닫힘에 도달하면 빈 파지로 판단한다. 그리퍼를 열고 몇 cm 위로 후퇴한 뒤 정책을 다시 실행한다. 중간에서 멈추면 파지 성공으로 보고 개입하지 않는다.
- 반복된 실패 유형("닫았지만 들지 못함", 뒤집개)을 대상으로 한다. 정책이 원래 받는 그리퍼 관측만 사용한다.
- 표준 과제 제한 시간(20~45초)을 고려해 재시도는 1회로 제한한다.

**제안 3 — 지시 유형별 지시문 수정 규칙 탐색**

- 놓기 문구의 결과를 열기/닫기, 목적지가 명시된 Hard 놓기(결합 이미지 0/4), lab 지시로 확장한다. 유형마다 후보 문장 3~5개를 같은 장면에서 비교한다.
- 판정은 기존처럼 짝지은 McNemar 검정을 쓴다.

**제안 4 — 행동 샘플 합의 (보조)**

- 흐름 기반 행동 헤드에서 같은 관측으로 K=4~8개 행동 묶음을 한 배치로 생성하고, 관절 공간 중앙값 또는 가장 가까운 묶음을 선택한다.
- 목적은 픽셀 민감도에 따른 실행 간 변동 감소다. 현재 최대 지연 4.8초에 대한 추가 지연을 15초 제한 안에서 측정한다.

**우선순위를 낮출 항목**

- 2,000개 대규모 학습 계획: 지금까지 학습 개입은 모두 역효과였고, 디스크 여유는 약 1.9GiB, 마감까지 약 10일이다.

**제안 일정**

| 날짜 | 할 일 |
|---|---|
| 12-03~04 | `35e5880f40dc13b4`의 네 항목 확인. 시뮬레이터 분류기와 제안 2 구현 |
| 12-05 | 제안 1 + 2 이미지 로컬 검증 후 제출 |
| 12-06~09 | 제안 3 결과 반영, 하루 2회 제출 |
| 12-10~12 | 최종 이미지 고정(마지막으로 채점된 제출이 결선 기준) |

### MolmoBot-DROID 단독 정책 공식 결과

공식 210회 채점 완료 후 Total은 **19.25%**로 기존 최고 대비 **−19.40%p**였다. MolmoSpaces 표준은 10/50에서 20/50으로 늘었고, 두 lab의 성공 합계는 56/110에서 15/110으로 줄었다. 다음 실험은 MolmoAct2를 기본으로 유지하면서 MolmoBot의 집기·놓기 이득을 보존할 수 있는지 검증한다. [항목별 결과와 다음 연구 계획](stage2-35e5880f40dc13b4.md)


### Devin 제안 2: 공식 결과 기반 2단계 분기 이미지 (12-03 `35e5880f40dc13b4` 분석)

`35e5880f40dc13b4` 공식 결과와 기존 채점 기록을 비교해 받은 제안이다. 예상 점수는 기존 단일 제출 점수를 그대로 재현한다고 가정한 산술값이며 측정하지 않았다.

**마지막 채점본 관리 (최우선)**

- 현재 마지막 채점본은 19.25%다. 결선 기준은 마감 전 마지막 채점본이므로, 더 나은 후보가 없더라도 12-12까지 MolmoAct2 5스텝(digest `sha256:c996c7b5…`)을 다시 제출한다. *(정정 12-06: 12-04 분기 후보 `7779620e87e38fda`(43.33%)가 이후 마지막 유점수 제출이 되어 이 경고는 해소됐다. 이후 FLUX 제출 두 건은 무점수였다.)*

**항목별 최강 모델** (공식 기록)

| 항목 | MolmoBot | MolmoAct2 5스텝 (2회) | π0.5 기본 (11-28) | 최선 |
|---|---:|---:|---:|---|
| MolmoSpaces 표준 | **40%** | 20 / 22% | 4% | MolmoBot |
| MolmoSpaces lab | 9% | **56 / 62%** | – | MolmoAct2 |
| RoboLab 표준 | 11% | 30 / 25% | **약 44.5%** | π0.5 |
| RoboLab lab | 18% | **45 / 42%** | 약 41.8% | MolmoAct2 ≈ π0.5 |

- MolmoBot의 MolmoSpaces 표준 상승(10~11/50 → 20/50)은 두 비율 검정 p≈0.03으로 노이즈일 가능성이 낮다. 추가 성공 10건 중 9건이 집기·놓기였다.
- lab 에피소드를 MolmoBot으로 잘못 보내면 기대 성공이 약 0.47건 줄고, 표준 집기를 MolmoAct2에 남기면 약 0.2건 줄어든다. 분기기는 확실할 때만 MolmoBot을 선택한다.
- π0.5 RoboLab 값은 11-28 1회 제출의 역산값이다(공개 baseline RoboLab 46.1%).

**1단계 — 시뮬레이터 단위 분기 (지시문 분류 없음)**

- MolmoSpaces → MolmoAct2 5스텝, RoboLab → π0.5 기본(`positro/pi05-droid`).
- 예상 Total 41.1~43.0% (MolmoSpaces 39.0 / 42.9%, RoboLab 43.1%).

**2단계 — MolmoSpaces 표준 집기·놓기만 MolmoBot**

- 예상 상한 Total 45.9~47.3% (완벽 분기 가정). RoboLab을 MolmoAct2로 두면 43.4%로, [결과 문서](stage2-35e5880f40dc13b4.md)의 계산과 같다.

**검증 순서**

1. 네 평가 result.json의 지시 210개와 관측으로 분기기를 오프라인 검사한다. 합격 기준은 MolmoSpaces lab → MolmoBot 오분류 0건이다. RoboLab은 1단계에서 갈라지므로 MolmoBot으로 가지 않는다.
2. 시뮬레이터 구분은 descriptor를 쓰되, 빈 문자열에 대비해 카메라 키·해상도·상태 범위 예비 분류기를 둔다. RoboLab 관측 로그로 확인한다.
3. 세 모델의 24GB 슬라이스 적재(π0.5 약 8.4GB 추가), 이미지 55GB 제한, 12세션 동시 실행의 15초 제한을 측정한다.
4. 1단계를 먼저 제출해 안전한 채점본을 확보한 뒤 2단계를 제출한다.

**미루는 항목:** 파지 재시도와 행동 샘플 합의(위 제안 2·4)는 분기 이미지가 끝난 뒤 검토한다.

### 지시 유형별 모델 선택 후보의 로컬 비교

MolmoAct2 5스텝을 기본으로 사용하고 일부 집기·놓기 지시에서 MolmoBot을 호출했다. 첫 후보는 단순 집기 지시와 주방 물체 명칭으로 전환 여부를 정했다. 두 번째 후보는 물체와 목적지가 함께 명시된 놓기 지시도 MolmoBot으로 보내고 원문을 유지했다. 시뮬레이터 식별자는 사용하지 않았다. 두 번째 후보의 놓기 평가에는 목적지가 명시된 미사용 장면 8개가 포함됐다.

| MolmoSpaces 표준 로컬 평가 | 장면 수 | MolmoAct2 5스텝 | 분기 후보 | MolmoBot 단독 |
|---|---:|---:|---:|---:|
| 첫 후보 개발 | 8 | 1 | 6 | 미측정 |
| 첫 후보 독립 검증 | 12 | 0 | 7 | 7 |
| 두 번째 후보 독립 검증 | 16 | 3 | 12 | 13 |

서로 다른 36개 장면에서 총 100회 실행했다. 짝마다 지시, 카메라 순서, 초기 관절 및 물체 위치를 대조했다. 놓기는 받침 위치까지 대조했다. 15초 제한과 추론 시간 차감을 적용했고 100회 모두 채점됐다. 두 후보는 서로 다른 장면에서 평가했으므로 7/12와 12/16을 직접 비교해 지시문 변경 효과를 추정할 수 없다.

두 번째 후보의 집기는 5/8, 놓기는 7/8이었다. MolmoAct2는 각각 3/8, 0/8이고 MolmoBot 단독은 6/8, 7/8이었다. MolmoAct2와의 짝 비교에서 후보만 성공한 장면은 11개, 기준 모델만 성공한 장면은 2개였다. 단독과 달랐던 토마토 집기 한 장면도 후보가 MolmoBot을 선택했다. 실행 차이의 원인은 확인되지 않았다.

공식 리플레이 지시 210개에 두 번째 후보의 선택 규칙을 적용했다. MolmoBot 선택 건수는 MolmoSpaces 표준 32/50, MolmoSpaces lab 0/55, RoboLab 표준 1/50, RoboLab lab 0/55였다. RoboLab에서 전환된 지시는 주황 계량컵 집기였다. 이 검사는 지시별 모델 선택을 확인한다. 두 lab과 RoboLab의 새 시뮬레이션 점수는 미측정이다. 설치된 로컬 평가 목록에는 해당 세 항목이 없으며 RoboLab 환경도 설치되어 있지 않았다.

RTX A5000 두 장에서 복제본당 12세션으로 집기와 서랍 열기 지시를 섞어 2회씩 호출했다. 48/48이 응답했고 최장 4.167초였다. 로컬 이미지 이름은 `phail-local/molmobot-act2-task-route:explicit-v1`이다. 실행 코드와 결과는 `~/demo_gen/molmobot_pilot/paired_scale_v1/route_dec03/`에 보관했다. MolmoAct2 대비 개선은 두 독립 검증에서 관찰됐지만 기존 MolmoBot 단독의 집기·놓기 성적을 넘지 못했고 네 평가 항목의 가중 최고점도 확인하지 못해 제출을 보류했다.

---

## 2026-12-04 (금) RoboLab 실행과 lab 분기 검증

RoboLab v0.3.3과 공식 비교용 Isaac Sim 5.0을 설치했다. 녹화 동작을 재생하는 종단 시험을 기본 headless 환경과 X11 연결 환경에서 각각 실행했다. 두 번 모두 서버가 포트를 열기 전 RTX 장면 렌더러에서 종료 코드 139로 끝났다. 이 실행에서는 평가된 에피소드가 0개다. 호스트 드라이버는 NVIDIA 595.84이고 독립 Warp 검사는 A5000 두 장을 인식했다. NVIDIA는 5.1에서도 유사한 렌더러 충돌을 보고했다. [NVIDIA 기술 답변](https://forums.developer.nvidia.com/t/isaac-sim-5-1-0-crashes-on-startup-with-rtx-4090-on-ubuntu-24-04-4-segfaulting-in-librtx-scenedb-plugin-so-after-iommu-was-disabled/371957)

공식 MolmoSpaces lab 55개와 RoboLab lab 55개의 리플레이에서 각 장면의 첫 외부 카메라 두 장과 손목 카메라 한 장, 실제 지시문을 추출했다. 동일한 고정 로봇 상태와 시드 41·83으로 기존 MolmoAct2 5스텝 이미지 및 두 모델 분기 이미지의 행동 시퀀스를 대조했다. 220회 모두 모양이 일치하고 유한했으며 최대 절대 차이는 0이었다. 이는 추론의 동등성 검사이며 폐루프 성공률은 미측정이다. 결과 파일은 `~/demo_gen/molmobot_pilot/paired_scale_v1/route_dec03/lab_all/result.json`이다.

기본 RoboLab 카탈로그 120개 중 공식 RoboLab 표준 과제 ID는 50/50개, lab 과제 ID는 0/55개가 일치했다. 공식 두 항목의 ID를 제외하고 표준 개발 과제 8개와 확인 과제 16개를 모델 실행 전에 추첨했다. 목록과 평가 실행기는 `~/demo_gen/robolab_dec04/`에 있다. 연습용 물리 엔진에서 얻는 점수와 공식 조건의 점수는 구분한다.

공식 비교용 환경을 유지하고 별도로 설치한 Isaac Sim 6.0.1에서 장면 초기화 2회와 로봇 동작 12스텝을 확인했다. 02:16 KST 기준 MolmoAct2 5스텝이 머그 쌓기와 파스타 도구 집기를 각각 0.000점으로 마쳤다. 두 에피소드 모두 정상 채점됐다. 같은 8개 개발 과제에서 π0.5의 평균 부분 점수가 높으면 따로 고정한 16개 확인 과제로 자동 진행한다. RoboLab의 초기 장면 시드는 고정할 수 없어 모델별로 같은 과제 ID를 짝짓는다.

MolmoSpaces 표준은 공식 16개 벤치마크의 구성에 맞춰 새로운 50개 장면(집기 18, 놓기 24, 열기 4, 닫기 4)을 사전에 고정했다. RoboLab 연습이 GPU를 반납하면 MolmoAct2, MolmoBot 단독, 두 모델 분기 이미지가 같은 장면을 실행한다. 완료·채점된 에피소드만 5분마다 집계한다. 결과는 `~/demo_gen/robolab_dec04/status.json`, 장면 목록은 `~/demo_gen/molmobot_pilot/paired_scale_v1/route_dec03/balanced50/plan.json`에 있다.

### π0.5 공식 재제출과 로컬 비교 중간 결과

12월 4일 08:34 KST, 팀 요청으로 11월 28일과 같은 π0.5 DROID 이미지를 Stage 2에 재제출했다. 제출 ID는 `c8c6e43fb08cd62`, 이미지 digest는 `sha256:7f371ad1548a7d09979cdde1a96c13c9d2ecefc32c5e1057ad66f97d2bcf289f`다. 접수 시 대기열 7번째였으며 네 부문 모두 대기 중이었다. 매시 정각 공식 상태를 조회해 완료 시 이전 π0.5와 MolmoAct2 최고 제출의 부문별 점수를 비교한다. [공식 제출 페이지](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=c8c6e43fb08cd62)

RoboLab 연습 환경에서 π0.5와 MolmoAct2의 평균 점수는 개발 8개에서 각각 0.375와 0, 독립 확인 16개에서 0.3125와 0.25였다. 확인 과제 중 π0.5만 성공한 것은 CookingClearPlateTask 한 건이었다. MolmoSpaces 표준 50개 장면에서는 분기 후보 15개, MolmoAct2 6개 성공이었다. 분기 후보만 성공한 장면은 11개, MolmoAct2만 성공한 장면은 2개였다. MolmoBot 단독과의 비교는 진행 중이다.

### 독립 50개 장면 확인 및 추가 제출 결정

12월 4일 16:08 KST에 세 이미지의 독립 검증 150건이 모두 채점됐다. MolmoAct2는 13/50, MolmoBot 단독과 분기 후보는 각각 20/50이었다. 분기 후보는 닫기 3/4, 열기 0/4, 집기 7/18, 놓기 10/24였다. 앞서 고정한 첫 50개를 합산하면 MolmoAct2 19/100, MolmoBot 36/100, 분기 후보 35/100이다. 분기 후보의 두 lab 부문은 로컬에서 실행할 수 없었다. 팀이 추가 공식 제출로 네 부문을 측정하기로 결정했고, RoboLab 연습 환경에서는 같은 이미지로 별도 측정을 시작했다. [제출 계획](superpowers/plans/2026-12-04-stage2-submission.md)

17:09 KST에 공식 Stage 2가 분기 후보를 접수했다. 제출 ID는 `7779620e87e38fda`, 레지스트리 digest는 `sha256:b679f1d95038036bb4ac474d1c3ff677c55f12b3aaa2259938d13696f4dff53a`다. 접수 직후 대기열은 11번째였으며, 공식 상태를 매시간 조회한다. [공식 제출 페이지](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=7779620e87e38fda)

**12월 4일 17:33 KST 채점 전 예상.** 분기 후보의 예상 종합 점수는 **42.0~42.9%**, 예상 팀 순위는 **25위 유지**다. MolmoSpaces 표준에서 분기 후보는 MolmoAct2보다 첫 50개 장면에서 9건, 독립 검증 50개에서 7건 더 성공했다. 공식 표준 50개에서도 7~9건을 더 성공하고 나머지 세 부문 점수가 팀 최고 제출과 같다고 가정하면, 팀 최고 38.65%에 `(7~9)/210 × 100`을 더한 값이다.

당시 공개 보드 24위는 44.60%로 OPG보다 5.95%p 높았다. 다른 팀 점수가 그대로라면 MolmoSpaces 표준의 개선만으로 24위에 오르려면 기존 공식 성적보다 최소 13건을 더 성공해야 한다. 이 예상 시점에 MolmoSpaces 두 부문은 실행 중이었고 RoboLab 두 부문은 대기 중이었다. 공식 점수는 아직 없었다. [공식 리더보드](https://competition.phail.ai/#leaderboard)

**12월 4일 19:02 KST 공식 결과.** 분기 후보가 210개 에피소드 채점을 마쳤다. 종합 43.33%로 기존 최고 38.65%를 4.68%p 경신했고, 공개 보드 순위는 예상대로 59팀 중 25위였다. 예상 상단(42.9%)을 0.43%p 웃돌았다. 24위(44.60%)와의 격차는 1.27%p다. MolmoSpaces 표준은 기존 최고 10/50에서 21/50, lab은 31/55에서 33/55로 올랐다. RoboLab 표준 평균 부분 점수는 30.33%에서 23.99%로 낮아졌고, lab은 25/55로 같았다. 다음 비교에서는 RoboLab 표준에서 어느 과제의 부분 점수가 줄었는지 먼저 확인한다. [부문별 공식 결과](stage2-7779620e87e38fda.md) · [공개 리더보드](https://competition.phail.ai/#leaderboard)

### RoboLab 표준 하락 과제 진단

공식 최고 MolmoAct2와 분기 후보의 RoboLab 표준 과제별 점수는 50개 중 후보 우세 1개, 동률 44개, 열세 5개였다. 하락한 다섯 과제의 지시문을 최신 제출 리플레이와 대조했다. 두 제출에서 에피소드 순서가 달라 지시문으로 대응시켰다. 다섯 지시는 모두 MolmoAct2 경로를 선택했다. 해당 리플레이의 첫 카메라 영상 3개, 동일한 고정 로봇 상태, 시드 41·83을 두 이미지에 입력한 결과, 10쌍 모두 첫 행동 묶음이 정확히 일치했다. GPU에서 직접 잰 모델 호출 중앙값은 기준 0.366초, 분기 0.360초였다. 실제 관절 상태 및 네트워크·동시 세션을 포함한 공식 응답 시간은 이 검사에서 측정하지 않았다.

바나나를 베이글 접시로 옮기는 과제는 두 MolmoAct2 제출에서 각각 0.5점, 이번 제출에서 0점이었다. 이번 약 90초 리플레이에서 팔이 바나나에 접근한 뒤에도 목표 접시 위에 놓기가 완료되지 않았다. 영상만으로 접촉력이나 파지 안정성을 판정하기 어렵다. Isaac Sim 6 연습 환경에서 MolmoAct2, 분기 후보, π0.5를 세 번씩 실행하도록 등록했다. 모델 실행 순서를 회차마다 바꾸며, 기존 GPU 평가가 끝나면 시작한다. 검사 원본은 `~/demo_gen/molmobot_pilot/paired_scale_v1/route_dec03/robo_regression5/matched/`, 반복 평가 경로는 `~/demo_gen/robolab_dec04/banana-repeat/`이다.

### 12월 4일 주최 측 이메일 공지

- **오피스아워**는 12월 7일(월) **19:00~20:00 KST**에 Google Meet에서 열린다(10:00~11:00 UTC). 일본 시간대를 고려한 세션으로, 시작 시각은 도쿄 19:00, 싱가포르 18:00, 뉴델리 15:30, 베를린 11:00이다. 참가자는 질문과 피드백을 가져갈 수 있다. 사전 질문이나 참석 가능한 다른 시간대는 주최 측에 이메일로 보낼 수 있다. [Google Meet 참가](https://meet.google.com/oiw-rwgq-puk) · [주최 측 이메일](mailto:competition@phail.ai)
- **제출 한도**는 12월 4일 **21:10 KST**(12:10 UTC)부터 추가 공지가 있을 때까지 하루 **3회**다. 횟수는 매일 **09:00 KST**(00:00 UTC)에 초기화된다.
- **활동 팀 크레딧**으로 이번 주 대상 팀마다 시뮬레이션이나 주최 측 실물 로봇 실험에 쓸 수 있는 Positronic 플랫폼 크레딧 **30개**를 지급했다. 자격 요건은 최근 7일 이내에 자체 정책을 제출해 Stage 2 리더보드에서 베이스라인 모델 하나 이상을 앞선 기록이다. 공개 예제 이미지를 팀 이름으로 다시 올린 제출은 자격 산정에서 제외한다. 대상 팀에는 12월 4일 이메일로 바우처를 발송했다. [주최 측 공지](https://competition.phail.ai/updates)

### 지시문으로 π0.5 적용 범위를 정하는 실험

바나나 옮기기 연습 9건을 완료했다. MolmoAct2와 분기 후보는 각각 세 번 중 한 번 성공했고 π0.5는 모두 실패했다. 새 검증에는 쌓기(stack) 또는 bin·crate에 정리하는 지시(put, place, pack, sort)만 π0.5에 보내는 규칙을 고정했다. 이 규칙으로 기존 별도 실행 점수를 선택하면 개발 8개는 기존 1점에서 3점, 확인 16개는 2점에서 3점이다. 공식 리플레이 지시에 적용하면 RoboLab 표준 22/50, RoboLab lab 1/55, MolmoSpaces 표준 0/50, MolmoSpaces lab 1/55에서 정책이 바뀐다. 실제 제출 이미지의 종합 점수는 미측정이다.

21:43 KST에 기존 공식·개발·확인 과제와 겹치지 않는 8개 과제를 사전 고정하고 분기 후보와 π0.5를 각각 실행하기 시작했다. 추출된 8개는 모두 bin·crate 정리 과제로, 쌓기 성능은 이 표본으로 판단하지 않는다. 과제 ID와 기본 지시문을 짝지었으며 초기 상태는 실행마다 바뀔 수 있다. 결과는 `~/demo_gen/robolab_dec04/instruction-test/comparison.json`에 남긴다. 평균 부분 점수가 개선되면 단일 이미지로 배포했을 때의 GPU 메모리·응답 시간과 두 lab 부문의 영향까지 검증한다.

22:34 KST에 미사용 8개 과제의 모델별 실행 16건을 모두 채점했다. π0.5는 2/8, 기존 분기 모델은 1/8이었다. 망치 정리와 더 작은 물체를 통에 넣는 과제에서는 π0.5만 성공했고, 겨자를 왼쪽 통에 넣는 과제에서는 기존 모델만 성공했다. 나머지 5개는 양쪽 모두 0점이었다. 평균 점수 차이 +0.125는 순증 1건이다. 제출 이미지 사전 점검에서 기존 분기 이미지 41.45GB와 π0.5 이미지 31.00GB 사이에 공통 Docker 레이어가 없었다. 두 이미지를 통째로 합치면 약 72.45GB로 해제 후 55GB 제한을 넘는다. 선별한 가중치와 공유 런타임으로 구성한 단일 이미지의 크기·메모리·동시 요청 지연은 아직 미측정이다.

---

## 2026-12-05 (토) RoboLab 지시문 분기 독립 반복 검증

02:05 KST에 미사용 7개 과제를 두 정책으로 두 번씩 실행한 28회 평가가 끝났다. Isaac Sim 6 연습 환경에서 실행 순서를 뒤집은 두 번째 회차까지, 통·상자 정리 6개 과제는 기존 분기 모델과 π0.5가 각각 12회 모두 0점이었다. 그릇 쌓기 한 과제에서는 π0.5가 2회 모두 성공하고 기존 분기 모델은 2회 모두 실패했다. 앞선 8개 과제에서 본 통 정리의 순증 1건은 이번 표본에서 재현되지 않았다. 사전 기준에 따라 광범위한 지시문 분기를 위한 단일 GPU 부하 시험으로 넘어가지 않았다. 쌓기 결과는 한 과제 반복이므로 다른 물체에서 별도 확인이 필요하다. 결과 파일은 `~/demo_gen/robolab_dec04/instruction-replication/comparison.json`이다.

### 12월 8일 목표 제출 계획

1순위 후보는 공식 최고 43.33%를 기록한 MolmoAct2·MolmoBot 분기 모델(`7779620e87e38fda`)에 파지 실패 후 재관측·재접근을 최대 한 번 추가하는 버전이다. 통 정리에서 실패한 12회 모두 목표 물체와 그리퍼의 접촉이 기록됐으므로, 재시도가 필요한 단계를 먼저 확인한다. π0.5 쌓기 전용 후보는 다른 물체에서도 이득이 재현될 때 다시 검토한다.

| 일정 (KST) | 할 일과 판단 기준 |
|---|---|
| 12/5 | 실패 12회의 영상과 물체 높이·접촉 기록을 맞춰 들어올리기, 운반, 놓기, 다음 물체 선택 중 어디서 막혔는지 구분한다. 서로 다른 두 과제 이상에서 반복된 단계를 수정 대상으로 정한다. |
| 12/6~7 | 기존 모델, 행동 구간을 줄여 더 자주 관측하는 모델, 파지를 한 번 재시도하는 모델을 개발 장면에서 비교한다. 수정안 하나를 고정한 뒤 미사용 장면에서 두 차례 검증한다. 두 회차 모두 목표 과제의 순이득이 양수이고 기존 성공 장면군 점수가 유지되면 제출 후보로 선정한다. |
| 12/7~8 | 같은 조건에서 네 부문 가중 종합 점수가 기준 이미지를 앞서는지 확인한다. 제출할 이미지로 네트워크 차단, 24GB GPU 한 장, 복제본당 동시 12세션, 관측 전송 포함 15초 응답을 시험한다. 조건을 충족하면 12/8에 한 번 제출한다. 공식 조건 RoboLab이나 lab 점수가 미측정이면 보류하고, 대회 서버 측정이 필요하면 별도 승인을 받는다. |
| 12/9~11 | 제출 ID와 이미지 digest를 기록하고 매시간 상태를 확인한다. 210개 채점이 끝나면 기존 최고와 부문별 점수를 비교한다. 열세면 손실 원인 한 가지를 수정해 같은 기준으로 재검증한다. |
| 12/12 | 내부 마감일에 마지막 유점수 제출 ID와 digest를 확인한다. 최고 검증 모델이 이미 마지막이면 마무리하고, 열세 모델이 마지막이면 복구 제출 여부를 확인한다. 공식 마감은 12/14 08:59 KST다. |

검증 장면 구성과 부문별 가중치는 [상세 제출 계획서](superpowers/plans/2026-12-05-regrasp-submission.md)에 기록했다.

### 12월 5일 09:51 KST 로컬 학습·평가 서버 자원

| 항목 | 실측값 |
|---|---|
| CPU | AMD Ryzen 9 7950X, 16코어·32스레드 |
| 시스템 부하 | 최근 1분·5분·15분 평균 각각 0.38, 0.39, 0.33 |
| RAM | 총 61 GiB, 사용 18 GiB, 가용 43 GiB |
| 스왑 | 총 8 GiB, 가용 2.1 MiB |
| GPU | NVIDIA RTX A5000 2장, 각 24,564 MiB, 드라이버 595.84. 조회 시 사용률은 두 장 모두 0%, 메모리 사용량은 각각 126 MiB와 15 MiB |
| 저장공간 | 단일 NVMe의 루트 ext4 파일시스템 915 GiB. 패키지·빌드 캐시 정리 전 가용 2.3 GiB, 정리 후 약 14 GiB |

평가 영상 분석은 기존 파일을 바로 읽을 수 있다. 43.33% 제출 이미지를 로컬에서 확인했다. 같은 기반 이미지의 레이어를 재사용하면 수정분만 추가되지만, 가중치를 복사하는 전체 빌드는 별도로 공간을 확보해야 한다.

### 12월 5일 09:54 KST 병렬 연구 계획

로컬에서는 통 정리 실패 12회를 진단한다. 같은 시간에 플랫폼에서는 이미 제출한 분기 모델과 π0.5를 주최 측 GPU의 RoboLab 12과제에서 비교하도록 계획했다. 첫날 예약 상한은 두 모델 합계 6크레딧이다. 새 로컬 후보가 준비되면 같은 평가에서 기준 모델과 재비교하고, 12월 7일에 두 경로의 결과를 합쳐 다음 제출 후보를 결정한다. 계획 수립 시점에 가용 50크레딧, 예약 0이었다. [실험 일정·비용·판정 기준](superpowers/plans/2026-12-05-regrasp-submission.md)

오늘 로컬 분석의 완료 기준은 기존 실패 12회에 근거 시각을 붙이고, 서로 다른 두 과제 이상에서 반복된 실패 단계에 맞춰 수정안을 선정하는 것이다. 플랫폼 비교는 두 실행 ID와 예약액을 먼저 기록하고, 채점이 끝난 공통 과제의 부분 점수와 리플레이를 대조한다. [12월 5일 전용 액션플랜](superpowers/plans/2026-12-05-daily-actions.md)

### 12월 5일 오전 통 정리 실패 분석과 비공개 플랫폼 평가 접수

같은 분기 모델의 6과제 × 2회에서 손목·외부 카메라 프레임을 물체 접촉 및 높이 신호와 시뮬레이션 시각으로 맞췄다. 아래 초는 에피소드 내 시각이다. 통 진입은 시뮬레이터의 물체별 판정을 사용했다. 시작부터 통 안에 있던 키보드는 정책이 옮긴 물체에서 제외했다.

| 과제 | 첫 회차의 근거 | 역순 회차의 근거 |
|---|---|---|
| AnimalsInBin | 32.6초 도마뱀 접촉 중 최고 상승 23 mm, 통 진입 0 | 18.3초 도마뱀 170 mm 상승, 통 진입 0 |
| BlackItemsInBin | 65.4초 안경 진입, 나머지 정리 미완료 | 27.6초 안경 254 mm 상승, 새로 진입한 목표 0 |
| BlocksInBin | 14.2초 파랑, 39.8초 빨강 진입 후 나머지 두 블록 미완료 | 14.7초 파랑 진입 후 나머지 세 블록 미완료 |
| ClutterPumpkin | 12.1초 큰 호박 진입, 작은 호박 미완료 | 14.7초 큰 호박 진입, 30.5초 작은 호박 143 mm 상승 후 진입 미완료 |
| DishesInBin | 15.8초 그릇, 140.4초 머그 하나 진입. 남은 머그는 167.4초 209 mm 상승 후 진입 미완료 | 151.2초 머그 접촉 중 최고 상승 12 mm, 진입 0 |
| SmallPumpkinInBin | 7.2초 접촉 중 최고 상승 37 mm, 진입 0 | 58.5초 접촉 중 최고 상승 6 mm, 진입 0 |

12회 중 6회, 4개 과제에서 모델이 목표 물체를 하나 이상 통에 넣고도 과제를 끝내지 못했다. 블록 두 회차와 큰 호박 첫 회차에서는 남은 목표에 접촉도 기록되지 않았다. 반면 식기 첫 회차와 호박 역순 회차에서는 남은 목표까지 들어 올렸다. 따라서 첫 수정안은 **다중 물체 지시에서 놓은 직후 행동 묶음을 짧게 끊고 재관측해 남은 목표로 진행하는 방식**으로 정한다. 첫 개발 장면은 BlocksInBin 두 회차와 ClutterPumpkin 첫 회차다. ClutterPumpkin 역순 및 DishesInBin 첫 회차는 남은 목표를 이미 들어 올리는 비교 사례다. 기존 성공 보존 검사는 MustardInLeftBin의 fresh-hybrid 회차와 MoveBananaToBagelPlate의 repeat3-hybrid 회차로 고정한다. 표본은 개발용이며 개선 효과는 수정 후보 실행 후 측정한다. 통 진입이 없었던 회차에서 운반 중 낙하와 잘못된 위치에서의 방출은 추가 확인이 필요하다. 원본 신호와 동기화한 대표 영상 프레임은 로컬의 `~/demo_gen/robolab_dec05/`에 저장했다.

09:58 KST 팀 조직의 비공개 `robolab.subset_12`에 기존 분기 모델과 π0.5를 접수했다. 실행 ID는 각각 `4f0c31297846ff61`, `36c33c376a8f5bd`, 재시도 키는 각각 `opg-dec05-subset12-hybrid-v1`, `opg-dec05-subset12-pi05-v1`이다. 접수 후 계정 전체 예약은 0에서 5.8437크레딧으로 증가했다. 실행별 예약액은 접수 응답에 없었다. 매시 정각 상태를 조회하고 양쪽 결과 파일이 공개되면 과제별 부분 점수표를 생성한다. [플랫폼 상태 및 비교표](robolab-subset12-2026-12-05.md)


### 12월 5일 10:40 KST 재관측 후보 검증 착수

12월 6일로 잡았던 후보 비교를 오늘 시작했다. 블록·호박 정리와 기존 성공 과제인 겨자 정리·바나나 옮기기를 기존 분기 모델과 재관측 후보로 각각 두 차례 실행한다. 두 번째 회차는 정책·과제 순서를 뒤집는다. 총 16회이며 같은 과제의 초기 상태는 재설정될 수 있다. 이전 실행 속도로 첫 점수는 시작 후 약 10~20분, 전체 개발 비교는 약 1~2시간을 예상한다. 재시도와 환경 기동 지연은 별도다.

오늘 오후에는 개발 비교에서 목표 과제 순이득과 기존 성공 보존을 확인한 경우에만 후보를 동결하고 미사용 장면 두 회차 검증에 착수한다. 플랫폼 기존 모델 비교는 병렬로 계속한다. 제출 판단은 가능한 한 12월 6~7일로 당긴다. 같은 조건의 네 부문 가중 로컬 최고점과 서빙 검증이 모두 확보되는 시점에 공식 제출한다.

로컬 후보 이미지 ID는 `sha256:8b56494a48fa8a906497023d972ef3f7d8752406b62092dab5e50b6b37cd4e9c`다. 대상 통 정리 지시에서 그리퍼가 닫혔다가 열리는 예측을 만나면 한 스텝 더 실행한 뒤 다시 관측한다. 물체가 실제로 통에 들어갔는지는 이 신호만으로 알 수 없다. 로컬 평가 경로는 `~/demo_gen/robolab_dec05/reobserve/`다.

### 12월 5일 12:56 KST 재관측 후보 판정과 RoboLab 비공개 결과

12:04에 로컬 16회 채점을 완료했다. 기준·후보 모두 겨자 정리 2/2, 블록·호박·바나나 각 0/2로 총 2/8이었다. 후보의 행동 구간 단축은 두 회차 서버 로그에서 각각 3회와 1회 기록됐다. 목표 과제 순이득이 0이므로 이 후보의 제출과 미사용 장면 평가를 보류한다.

플랫폼 12과제 평균 부분 점수는 π0.5 62.50%, 분기 모델 38.89%다. π0.5 우세 4개, 동률 8개로 차이는 +23.61%p였다. 두 모델 각 과제 1회씩의 비공개 RoboLab 결과다. 계정 예약이 해제된 뒤 가용 잔액은 45.6058크레딧이다. [과제별 비교](robolab-subset12-2026-12-05.md)

다음 로컬 실험으로 흰 머그 쌓기와 지정 순서 블록 쌓기에서 π0.5와 기존 분기 모델을 실행 순서를 뒤집어 각 2회 비교한다. 두 과제에서 쌓기 전용 분기를 검토할 근거가 재현되는지 확인한다. 실행 경로는 `~/demo_gen/robolab_dec05/stack-repeat/`다.

### FLUX 3 Action DROID 양자화 후속 연구

12월 5일, FLUX를 24GB 환경의 로컬 평가 후보에 다시 포함했다. Black Forest Labs는 DROID 모델의 BF16 추론에 H200 메모리 약 32GB가 필요하며, FP8 양자화와 텍스트 인코더 오프로딩을 함께 적용하면 24GB 카드에서 구동할 수 있다고 보고했다. 개발사가 DROID용 FP8r 체크포인트도 공개했다. 우리 RTX A5000 및 대회 GPU에서의 지연과 Stage 2 점수는 미측정이다. [공식 모델 카드](https://huggingface.co/black-forest-labs/flux-3-action-droid) · [공식 구현](https://github.com/black-forest-labs/flux-action)

1. **단일 GPU 구동.** 공식 체크포인트의 버전과 실행 옵션을 고정한다. RTX A5000 한 장에서 지원되는 FP8 연산 경로를 확인하고, 오프로딩을 켠 상태에서 첫 행동을 생성할 때와 반복 추론할 때의 최대 GPU 메모리, 호스트 RAM, 응답 시간을 기록한다.
2. **대회 서빙 조건.** 같은 이미지로 네트워크를 차단하고 복제본당 1세션과 12세션을 비교한다. 관측 전송부터 응답까지 p50·p99·최댓값, 15초 초과 건수, 메모리 부족 여부를 기록한다. 로컬 A5000과 대회 GPU의 측정 환경을 명시한다.
3. **로봇 과제 점수.** 사전 고정한 RoboLab 과제에서 FLUX, 기존 43.33% 분기 모델, π0.5를 같은 조건으로 반복 평가한다. 집기·쌓기·통 정리별로 새로 얻은 점수와 잃은 점수를 기록한다. 개선이 재현되면 미사용 장면과 네 부문 가중 로컬 종합 점수를 검증하고 기존 최고를 경신한 후보만 제출 대상으로 삼는다.

양자화 정밀도가 로봇 행동에 미치는 영향을 해석할 참고 문헌으로 FoldQuantVLA를 기록한다. GR00T N1.7의 실물 4과제에서 균일 4비트 구성은 성공률 80.0%, 일부 연산을 8비트로 유지한 구성은 92.5%였다(구성당 80회). FLUX의 성공률과 비교하려면 위 로컬 평가가 필요하다. [FoldQuantVLA 논문](https://arxiv.org/abs/2609.24433)

---

### 12월 5일 13:23 KST 쌓기 반복 비교 결과

실행 순서를 뒤집어 두 차례 비교했다. 흰 머그 쌓기에서 π0.5는 2/2, 기존 분기 모델은 0/2였다. 지정 순서 블록 쌓기는 두 모델 모두 0/2였다. 앞선 비공개 12과제 평가에서는 π0.5가 노란 블록을 빨간 블록 위에 쌓는 과제에서 1점을 얻었지만, 다른 블록 쌓기 지시까지 우세가 이어지지는 않았다. 이에 따라 흰 머그 쌓기 지시만 π0.5로 보내는 후보를 골랐다. 로컬 채점 원본은 `~/demo_gen/robolab_dec05/stack-repeat/runs/probe/`에 있다. [비공개 평가의 과제별 점수](robolab-subset12-2026-12-05.md)

### 12월 5일 15:15 KST 흰 머그 후보 검증과 FLUX 외부 실행 비용

**흰 머그 후보.** 15:06부터 시뮬레이터가 제공한 자연어 지시로 기존 정책 이미지 둘 중 하나를 선택하는 로컬 비교를 시작했다. 첫 회차 4건에서 흰 머그는 기준 0점·후보 1점, 기존 성공 과제인 겨자 정리는 양쪽 모두 1점이었다. 15:15 확인 시 총 8건 중 4건이 채점됐고 역순 회차가 진행 중이었다. 이 실험은 과제별 정책 선택을 검증하며, 단일 제출 이미지의 메모리와 지연은 별도 측정 대상이다. 실행 경로는 `~/demo_gen/robolab_dec05/white-mug-route/runs/fresh/`다.

**FLUX 빌드.** 로컬 GPU를 사용하는 동안 외부 CPU 빌더에서 공식 DROID FP8r 가중치(`variants/gd-fp8r`)를 담고 텍스트 인코더 오프로딩을 켠 이미지를 준비할 수 있다. Positronic의 기존 FLUX Dockerfile은 기본값이 BF16이다. 현재 환경에서 DROID와 공용 인코더 저장소에 접근했을 때 모두 HTTP 401을 받아, 빌드 전에 두 저장소를 읽을 수 있는 Hugging Face 인증이 필요하다. GitHub Team·Enterprise Cloud용 Linux x64 4코어 빌더의 정가는 분당 $0.012다. 빌드와 푸시에 60분이 걸리면 $0.72, 120분이면 $1.44다. 두 금액은 실행 시간에 따른 예시이며 실제 빌드 시간은 미측정이다. [공식 FP8r 체크포인트](https://github.com/black-forest-labs/flux-action) · [Positronic Dockerfile](https://github.com/Positronic-Robotics/positronic/blob/main/docker/Dockerfile.serve-flux3-action) · [GitHub 빌더 요금](https://docs.github.com/en/billing/reference/actions-runner-pricing)

**FLUX 평가 예산.** 외부 빌드의 Positronic 크레딧 사용량은 0이다. 이미지가 준비되면 플랫폼 GPU에서 FLUX만 `robolab.subset_12`에 한 번 실행해 기존 두 모델의 점수와 비교할 수 있다. 이전 두 실행은 합산 5.8437크레딧을 예약했고, 종료 후 계정 잔액은 50에서 45.6058로 줄었다. 합산 차감액 4.3942를 기준으로 회당 평균은 약 2.2크레딧이다. FLUX 1회 예산은 3크레딧으로 추정하며 실제 금액은 과제별 시뮬레이션 시간에 따라 달라진다. 기록 시점에 FLUX 빌드·평가 지출은 0, 계정 예약액은 0이었다. [팀 평가 기록](robolab-subset12-2026-12-05.md) · [RoboLab 과금 기준](https://blog.positronic.ro/hardware-testing-criteria-for-third-party-robotic-policy-evaluation)


### 12월 5일 15:20 KST FLUX 크레딧 평가 접수 준비

확인한 팀 GitHub 조직은 Free 플랜이다. 위에서 비용을 예로 든 대형 빌더 대신 표준 Ubuntu CPU 러너를 사용하는 수동 빌드 워크플로를 작업 트리에 추가했다. Positronic 이미지의 인코더와 서버를 재사용하고, DROID의 공식 `variants/gd-fp8r`만 추가한다. 체크포인트 매니페스트의 SHA-256 검사를 거쳐 CPU 오프로딩을 기본값으로 설정한다. Dockerfile 정적 검사는 통과했다. 현재 DROID 가중치 조회는 HTTP 401이며 실제 이미지 빌드와 24GB 추론은 미검증이다. [빌드 레시피](../docker/flux-fp8r/Dockerfile) · [GitHub Actions 워크플로](../.github/workflows/build-flux-fp8r.yml)

외부 빌드에는 GitHub Actions 시크릿 `HF_TOKEN`(DROID 읽기)과 `DOCKERHUB_TOKEN`(팀 이미지 쓰기)이 필요하다. 워크플로를 기본 브랜치에 반영한 뒤 `Build FLUX FP8r policy`를 실행하면 빌드 요약에 이미지 digest가 출력된다. Positronic 인증이 설정된 환경에서 `scripts/submit_flux_fp8r.sh sha256:<digest>`를 실행하면 팀 조직의 비공개 `robolab.subset_12` 평가를 요청한다. digest별 재시도 키를 고정했다. 시뮬레이터 카탈로그 평가는 사전 견적 API에서 지원하지 않아 3크레딧은 계획 예산이다. 15:20 기준 제출 ID와 신규 예약액은 없다. [접수 스크립트](../scripts/submit_flux_fp8r.sh)


### 12월 5일 FLUX 외부 빌드 실행과 비공개 접수 대기

`5042cf8`을 기본 브랜치에 반영하고 GitHub Actions 실행 `47489779087`을 시작했다. 첫 시도는 자격 증명 검사에서 종료됐다. 팀 Docker Hub 이미지의 쓰기 권한을 확인해 저장소 시크릿 `DOCKERHUB_TOKEN`을 등록했다. 남은 조건은 공식 DROID FP8r 가중치를 읽을 수 있는 저장소 시크릿 `HF_TOKEN`이다. 로컬 사용자 서비스 `phail-flux-fp8r-submit`은 시크릿 등록을 확인하면 같은 워크플로를 재시도한다. 성공한 실행의 digest를 확인해 팀 비공개 RoboLab 12과제에 접수하고 `~/demo_gen/robolab_dec05/flux-fp8r/receipt.log`에 응답을 저장한다. 현재 플랫폼 제출 ID와 신규 예약액은 없다. [외부 빌드 실행](https://github.com/orocapangyo/phail2026/actions/runs/47489779087)

흰 머그 로컬 비교는 8건 채점을 완료했다. 흰 머그는 기준 0/2·후보 2/2, 겨자 정리는 양쪽 모두 2/2였다. 원본은 `~/demo_gen/robolab_dec05/white-mug-route/runs/fresh/`에 있다.


### 12월 5일 15:55 KST 당일 실험 결론과 FLUX 비공개 평가 접수

플랫폼 비교에서 점수가 갈렸던 네 과제의 손목·외부 영상과 물체 상태 신호를 대조했다. 노란 블록에서는 목표 파지, 흰 머그에서는 파지 후 세우기, 큐브·바나나에서는 그릇에 넣고 다음 물체로 넘어가는 단계까지 차이가 났다. 초록색 채소 블록에서 π0.5의 0.5점은 파지 조건에서 얻었고 높이 조건은 미달이었다. 따라서 π0.5의 이득에는 파지와 파지 이후 동작이 모두 포함된다. 로컬 흰 머그 쌓기 후보의 2/2와 플랫폼의 머그 세우기 ⅓점은 서로 다른 과제다. [네 과제의 영상 시각과 판정](robolab-subset12-2026-12-05.md#점수가-갈린-네-과제의-리플레이)

FLUX FP8r는 3차 외부 빌드에 성공해 15:52에 팀 크레딧 평가에 한 번 접수했다. 제출 ID는 `704a196dd98db875`, 이미지 digest는 `sha256:735125dcc6cbe07a3c10d69ea5b895329bf5b16555ca925d192b38b229aa1cd1`, 재시도 키는 `opg-flux-fp8r-subset12-735125dcc6cbe07a3c10`이다. 접수 후 2.9218크레딧이 예약됐고 가용 잔액은 42.6840이었다. 15:54 조회 시 대기 1번, 채점 0건이었다. 앞선 두 모델의 합산 실제 차감액은 4.3942크레딧이며 실행별 차감액은 조회 응답에서 제공되지 않았다. [성공한 빌드](https://github.com/orocapangyo/phail2026/actions/runs/47489779087/attempts/3) · [FLUX 평가 상태와 결과](flux-robolab-subset12-2026-12-05.md)

통 정리 재관측 후보는 목표 과제 순이득이 0이어서 동결·미사용 장면 검증 조건을 충족하지 못했다. 후속 흰 머그 후보는 개발 장면 두 회차에서 이득이 있었고 겨자 정리는 양쪽 모두 유지했다. 단일 이미지 서빙과 미사용 장면 평가는 후속 제출 계획에 남긴다. 현재 공식 기준은 43.33% 분기 모델이다. [12월 5일 액션플랜](superpowers/plans/2026-12-05-daily-actions.md)


### 12월 5일 FLUX 3 Action DROID 파인튜닝 계획

**연구 질문.** 성공 시연으로 학습한 LoRA가 미사용 RoboLab 장면에서 FLUX의 반복 실패 한 가지를 줄이고 기존 성공은 유지하는지 확인한다. 첫 실험은 DROID BF16 체크포인트에 작은 어댑터를 학습하는 방식으로 정했다. 전체 가중치 학습의 공식 재현 예시는 8-GPU 분산 구성을 사용한다. LeRobot의 DROID LoRA는 설정 로딩까지 확인된 실험적 레시피로, 학습 전 과정과 과제 성능은 직접 검증해야 한다. 16:06 KST 기준 제출 `704a196dd98db875`는 대기 중이어서 FLUX의 실패 과제는 아직 선정하지 않았다. 아래 일정은 실험 목표다. [DROID LoRA 가이드](https://huggingface.co/docs/lerobot/main/flux3#droid-task-adaptation) · [전체 학습 레시피](https://github.com/black-forest-labs/flux-action/blob/main/docs/droid-finetune.md) · [FLUX 기준 평가](flux-robolab-subset12-2026-12-05.md)

| 일정(KST) | 실행할 일 | 다음 단계로 넘어가는 기준 |
|---|---|---|
| 12/5~6 · 과제와 데이터 선정 | FLUX 12과제 결과와 리플레이에서 실패 단계 하나를 골라 로컬에서 반복 확인한다. 해당 동작을 완수하는 시연과 기존 성공을 점검할 대조 과제를 확보한다. 초기 장면과 원본 에피소드 단위로 학습·검증·최종 평가 목록을 먼저 나눈다. | 학습 목록과 미사용 장면이 겹치지 않고, 대상 실패와 성공 시연을 영상 시각·판정으로 설명할 수 있어야 한다. 시연이 부족하면 새 개발 장면에서 추가 수집한다. |
| 12/6 · 데이터 변환과 24GB 시험 | 손목·외부 카메라 2대, 지시문, 관절 7개와 그리퍼의 측정값·명령값을 DROID 규약에 맞춰 15Hz로 동기화한다. 학습 리비전과 패키지 버전을 고정하고 A5000 한 장에서 BF16, 배치 1로 순전파·역전파·옵티마이저 갱신과 어댑터 저장·재로딩을 시험한다. | 한 구간을 영상과 명령으로 재생해 카메라 순서, 관절 단위, 그리퍼 개폐 방향, 시각 정렬을 확인한다. 손실이 유한하고 어댑터 가중치가 갱신돼야 한다. 최대 VRAM·호스트 RAM·스텝 시간을 기록한다. |
| 12/6~7 · 소규모 학습과 비교 | 공식 LoRA 설정을 출발점으로 개발용 소량 데이터에서 100회 옵티마이저 업데이트를 첫 점검 지점으로 둔다. 학습 전 BF16과 학습 후 BF16을 같은 추론 설정으로 비교한다. 미사용 장면에서 두 회차를 실행하고 두 번째는 모델 순서를 뒤집는다. | 두 회차 각각 목표군의 평균 부분 점수가 오르고 대조군 점수가 유지될 때 후보를 동결한다. 회차별 새 성공·잃은 성공과 표본 수를 함께 기록한다. |
| 12/7~8 · 배포 검증 | 어댑터 재적용 또는 병합 후 오프라인 이미지에서 같은 관측의 행동을 비교한다. 24GB 배포를 위해 FP8r 변환이 필요하면 변환 경로와 정밀도 손실을 별도 검증한다. 기존 FP8r 제출과도 동일 장면에서 비교한다. | 최종 digest로 폐루프 이득을 재현하고 네트워크 차단·24GB 한 장·동시 12세션·관측 전송 포함 응답 15초 조건을 확인한다. 이후 같은 비공개 12과제에서 후보 1회 평가를 검토하고, 공식 제출에는 기존 네 부문 가중 기준을 적용한다. [제출 판단 기준](superpowers/plans/2026-12-05-regrasp-submission.md) |

**확인한 데이터와 제약.** 로컬 흰 머그 후보 성공 에피소드 한 건에서 카메라 영상 3개, 지시문, `robot_state.q`, `grip`, `robot_command.joints`, `target_grip`을 확인했다. 관절 명령 286건은 각각 7차원이고 목표 그리퍼 명령도 286건이다. 이 에피소드는 변환 검사용으로 쓴다. 파지·접촉 등 시뮬레이터 내부 판정은 라벨 검증에만 사용한다. 첫 학습 전에 전체 데이터의 누락·시각 간격과 장면 분리를 점검한다. [DROID 입력·행동 규약](https://huggingface.co/docs/lerobot/main/flux3#droid-task-adaptation)

**자원과 중단 기준.** 서버에는 A5000 24GB 두 장이 있고 가용 디스크는 약 14GiB다 *(정정: 같은 날 캐시 정리와 체크포인트 원격 백업 후 73.15GiB)*. BF16 정책·공용 인코더·데이터·체크포인트의 저장 용량과 위치를 먼저 확보한다. 한 장에서 메모리가 부족하면 어느 연산에서 실패했는지 기록하고 그래디언트 체크포인팅과 동결 인코더의 메모리 사용을 확인한다. 여전히 한 스텝을 완료할 수 없으면 외부 학습 GPU의 비용을 산정한 뒤 규모를 결정한다. Positronic 크레딧은 완성된 정책의 평가 예산으로 잡는다. 현재 FP8r 제출은 guidance-distilled 변형이고 학습 출발점은 BF16 DROID이므로, 학습 효과는 동일 BF16 기준과의 비교로 판단한다. [공식 체크포인트 변형](https://github.com/black-forest-labs/flux-action) · [12과제 크레딧 기록](robolab-subset12-2026-12-05.md)

### 12월 5일 저녁 · FLUX 무점수 후속 검토

팀 크레딧 0.2330을 사용해 기본 24GB에서 녹색 물체 집기를 체크포인트별로 한 번씩 평가했다. 기존 4스텝은 부분 점수 0.5, 1스텝은 0.0이었다. 첫 호출 이후 왕복 지연 중앙값은 각각 1.159초와 0.323초였고, 총 18회 중 15초를 넘긴 호출은 없었다. 다음 검증은 4스텝에서 동시 요청 수를 늘려 대기 시간을 측정하는 것이다. [실행 ID·측정값·정산](flux-latency-review-2026-12-05.md)

### 12월 5일 · OpenPI π0.5 체크포인트 백업 및 복원 검증

비공개 Hugging Face 모델 저장소에 체크포인트 5개를 보존했다. 원본은 총 143개 파일, 44.45 GiB다. 파일 수와 용량은 각 디렉터리에 추가한 검증 목록 `SHA256SUMS`를 제외한 값이다.

| 체크포인트 / 저장 스텝 | 학습 이력과 용도 | 원본 파일 | 크기(GiB) | 복원용 고정 커밋 |
|---|---|---:|---:|---|
| `pick_lowlr_v2/699` | 시연 10개로 저학습률 700스텝 학습. 로컬 집기 0/20회 | 27 | 8.89 | [d42c8af0](https://huggingface.co/robert0631/phail2026-openpi-checkpoints/tree/d42c8af08a9707e4bb1685e5fa5dd404e9c8797a/pick_lowlr_v2/699) |
| `pick_combined_v3/2999` | 시연 224개를 혼합해 3,000스텝 학습. 로컬 집기 0/20회 | 28 | 8.89 | [bb56ffbc](https://huggingface.co/robert0631/phail2026-openpi-checkpoints/tree/bb56ffbcc14dff281b4f85e09b3ac2c8af80d4ca/pick_combined_v3/2999) |
| `datagen_pick_v1/2999` | 기본 시연으로 3,000스텝 학습. 아래 대조군과 교정 시연 혼합 모델의 공통 출발점 | 28 | 8.89 | [bf1ec6f6](https://huggingface.co/robert0631/phail2026-openpi-checkpoints/tree/bf1ec6f6dbe750888df6b8abfd12669ca2a8a191/datagen_pick_v1/2999) |
| `recovery_control_v1_200/199` | 오라클 시연 186개로 200스텝 추가 학습한 대조군 | 29 | 8.89 | [e8fc4008](https://huggingface.co/robert0631/phail2026-openpi-checkpoints/tree/e8fc4008559520e72c8b25431c34d50e461db677/recovery_control_v1_200/199) |
| `recovery_mixed_v1_200/199` | 오라클 시연 186개와 교정 시연 6개로 200스텝 추가 학습. 공식 제출에 사용 | 31 | 8.89 | [84cbabd9](https://huggingface.co/robert0631/phail2026-openpi-checkpoints/tree/84cbabd9a08dcdfa4eefeba771d8c02f89dda044/recovery_mixed_v1_200/199) |

각 백업에는 정책 파라미터(`params/`), 학습 상태(`train_state/`), 정규화 통계 등 에셋(`assets/`), 체크포인트 메타데이터(`_CHECKPOINT_METADATA`)가 들어 있다. 복원할 때는 표의 고정 커밋에서 해당 디렉터리를 내려받고, 그 안에서 `sha256sum --check SHA256SUMS`를 실행한다.

다섯 체크포인트 모두 고정 커밋에서 새 디렉터리로 복원해 원본 파일 전체의 SHA-256 일치를 확인했다. 네트워크를 차단한 A5000에서 `pi05_positronic_lowmem` 설정으로 각 정책을 로딩한 뒤 로컬 원본과 검증용 복사본을 정리했다. 검증 범위는 파일 무결성과 정책 로딩까지이며, 정리 직후 로컬 디스크 여유는 73.15 GiB였다.

### Devin 제안 3: RoboLab 전체를 π0.5로 보내는 시뮬레이터 단위 분기 (12-06 01:40 KST 검토)

12-04~12-06 기록을 검토하고 받은 제안이다. 예상 점수는 기존 공식 제출 점수를 그대로 재현한다고 가정한 산술값이며 측정하지 않았다.

**공식 RoboLab 점수 비교** (각 210회 공식 평가)

| RoboLab | 표준 | lab | RoboLab 합 |
|---|---:|---:|---:|
| π0.5 (11-28 / 12-04 `c8c6e43fb08cd62`) | 44.5 / 44.1% | 41.8 / 50.9% | 43.1 / 47.7% |
| MolmoAct2 계열 (11-30 / 12-01 / 12-04 `7779620e87e38fda`) | 30.3 / 25.0 / 24.0% | 45.5 / 41.8 / 45.5% | 38.2 / 33.8 / 35.2% |

- 비공개 `robolab.subset_12`에서도 π0.5 62.50%, 분기 모델 38.89%였다(과제별 1회).
- MolmoSpaces는 분기 모델이 앞선다(표준 42.0% 대 6.0%, lab 60.0% 대 47.3%).

**판단**

- 12-05 계획은 π0.5를 노란 블록 쌓기 한 과제에만 적용한다(기대 +0.48%p). π0.5를 넓게 쓰지 않은 근거는 Isaac Sim 6 연습 환경의 소표본(통 정리 양쪽 0/12, 그릇 쌓기 1과제)으로, 공식 평가 두 번과 비공개 12과제 결과보다 근거가 약하다.
- 시뮬레이터 단위 분기(MolmoSpaces → 현재 분기 모델 51.43%, RoboLab → π0.5 43.1~47.7%)의 예상 Total은 **47.3~49.5%**다. 현재 최고는 43.33%, 12-06 00:53 기준 24위 44.60%, 20위 48.51%다.
- 지시문 분류가 필요 없어 RoboLab 내부 오분기 위험이 없다.

**걸림돌과 검증 순서**

1. 두 이미지를 합치면 약 72.45GB로 55GB 제한을 넘는다. 필요한 가중치만 고르고 런타임을 공유하는 단일 이미지를 만든다.
2. 24GB 한 장에 세 모델(MolmoAct2·MolmoBot·π0.5)을 적재할 수 있는지 확인한다. 부족하면 기존 임베딩 CPU 배치 방식을 쓴다.
3. 시뮬레이터 구분은 현재 descriptor(`remote.robolab.droid`)로 하고, 빈 문자열에 대비해 카메라 키·해상도·상태 범위 예비 분류기를 둔다.
4. 네트워크 차단, 복제본당 12세션, 관측 전송 포함 15초 응답을 측정한다.
5. 비공개 `robolab.subset_12`에서 통합 이미지가 π0.5 단독 점수(62.50%)를 재현하는지 확인한 뒤 공식 제출한다.

## 2026-12-05 연구 마감

<!-- daily-close:2026-12-05 -->

[당일 액션플랜](superpowers/plans/2026-12-05-daily-actions.md)

**완료 기록 · 18개**

- **10:00~12:00** 통 정리 6과제의 실패 12회에서 손목·외부 영상과 물체 접촉·높이를 대조하고, 회차별 마지막 성공 단계와 시각을 기록했다. 원본은 `~/demo_gen/robolab_dec04/instruction-replication/runs/probe/`에 있다.
- **13:00~15:00** 들어 올리기·운반·놓기·다음 물체 선택 단계를 비교했다. 4개 과제에서 물체를 하나 이상 통에 넣고도 정리를 끝내지 못한 사례가 6회였다. 운반 중 낙하와 잘못된 위치에서의 방출을 구별하기 어려운 회차는 추가 관찰 대상으로 기록했다.
- **15:00~17:00 목표** 반복 실패에 맞춰 놓은 직후 다시 관측하는 후보를 선정했다. 블록·호박 개발 장면과 겨자·바나나 대조 장면을 고정했다.
- **10:40 일정 단축** 12월 6일 예정이던 개발 비교를 앞당겨 기존 모델·후보를 두 회차, 총 16회 실행했다. 두 번째 회차는 모델·과제 순서를 뒤집었다. 양쪽 모두 2/8, 목표 과제 순이득은 0이었다. 후보 동결과 미사용 장면 두 회차 검증은 보류했다.
- **후속 쌓기 실험** 흰 머그에만 π0.5를 적용한 후보를 검증했다. 흰 머그는 기존 모델 0/2·후보 2/2, 겨자 정리는 양쪽 모두 2/2였다.
- **17:00~18:00 목표** 실패 12회의 근거 시각, 수정안 선택 이유, 고정한 장면과 추가 관찰 대상을 연구일지에 남겼다. 연구일지
- **오전 접수** 기존 분기 모델과 π0.5의 이미지 digest·팀 조직을 확인하고 고유 transaction key로 접수했다. 실행 ID는 각각 `4f0c31297846ff61`, `36c33c376a8f5bd`다. 계획 상한은 각 3크레딧, 합계 6크레딧이었다. 분기 모델 기록 · π0.5 기록
- **채점·리플레이** 두 실행 모두 12/12회 채점됐다. 평균 부분 점수는 분기 모델 38.89%, π0.5 62.50%였다. π0.5가 앞선 4과제와 동률 8과제를 비교표에 표시하고, 점수가 갈린 4과제의 동작과 영상 시각을 기록했다. 과제별 점수·리플레이 분석
- **비용 기록** 두 실행의 합산 예약액 5.8437크레딧과 실제 차감액 4.3942크레딧을 기록했다. 실행별 금액은 응답에서 제공되지 않았다.
- **15:52 FLUX 접수** FP8r 이미지를 같은 12과제에 제출했다. 실행 ID는 `704a196dd98db875`, 접수 시 예약액은 2.9218크레딧이다. 매시간 상태를 조회하는 작업을 시작했다.
- **FLUX 종료·정산 확인** 플랫폼이 정책 응답 기한 초과(`latency_budget_exceeded`)를 보고했다. 채점 0/12로 비교 점수는 없고, 계정 예약은 0, 가용 잔액은 45.6058크레딧으로 돌아왔다. FLUX 평가 결과
- **변환 예제 선정** 흰 머그 성공 에피소드 한 건에서 손목 1대·외부 2대 영상, 지시문, 관절·그리퍼 측정 신호를 확인했다. 7차원 관절 명령과 목표 그리퍼 명령은 각각 286건이다.
- **15Hz 시각 정렬 측정** 흰 머그 성공 실행 `first-candidate-StackWhiteMugsTask-JxmRsi`에서 세 카메라의 347개 프레임은 시뮬레이션 촬영 시각이 모두 일치했다. 중앙 프레임 간격은 66.67ms였다. 관절 명령 286건 각각에 대해 명령 시각까지 수신된 최신 손목 영상의 촬영 시각은 66.67ms 앞섰다.
- **오늘 1번째 · FLUX FP8r** 제출 `3808a9d88bb50fdf`는 정책 응답 기한 초과로 무점수 종료됐다. 후속 유료 검토
- **로컬 자원 확인** 16:19 KST 실측 기준 A5000 두 장 모두 사용률 0%였고 GPU 0·1의 가용 VRAM은 각각 23,971·24,100 MiB였다. 호스트 RAM은 61 GiB 중 약 44 GiB가 가용했다. 12월 6일 배치 1 시험의 우선 대상은 GPU 1이며, 공유 서버이므로 실행 직전에 다시 확인한다.
- **작업 경로 준비** `~/demo_gen/flux_lora/data/`와 `~/demo_gen/flux_lora/checkpoints/`를 만들고 체크포인트 경로의 쓰기를 확인했다. 홈과 `/data`는 같은 NVMe를 쓴다. `uv cache prune` 결과 회수할 미사용 항목은 없었다.
- **대조군 체크포인트 원격 보존** `recovery_control_v1_200/199`를 비공개 저장소에 백업했다. 고정 커밋에서 복원해 원본 29개 파일 SHA-256 일치와 네트워크 차단 상태의 A5000 모델 로딩을 확인한 뒤 해당 로컬 사본과 검증용 복사본을 정리했다. 현재 디스크 여유는 37.63 GiB다. 복원용 커밋
- **잔여 체크포인트 4개 보존** `pick_lowlr_v2/699`, `pick_combined_v3/2999`, `datagen_pick_v1/2999`, `recovery_mixed_v1_200/199`를 비공개 저장소에 보존했다. 총 114개 파일의 SHA-256을 원본과 대조하고 A5000에서 네 정책을 각각 오프라인 로딩한 뒤 로컬 원본과 임시 복사본을 삭제했다. 작업 후 여유 공간은 73.15 GiB다. 복원용 고정 커밋

**미완료 및 이월 대상 · 9개**

- **16:10~17:00** 예제 한 구간을 15Hz 기준으로 재생해 카메라 순서, 명령과 영상의 시각 차이, 관절 단위, 그리퍼 개폐 방향을 기록한다.
- **17:00~18:00** 성공 시연과 대조 과제 후보를 목록화한다. 초기 장면·원본 에피소드별로 학습·검증·최종 평가 목록을 나누고 분할 간 중복과 부족한 시연을 기록한다.
- **17:00~18:00** BF16 가중치, 공용 인코더, 데이터, 체크포인트별 필요 용량을 산정하고 가용 공간·저장 위치를 연구일지에 남긴다. 12월 6일 A5000 24GB 한 장에서 배치 1로 LoRA 한 스텝을 시험할 때 사용한다.
- **녹색 물체 집기 실패 단계 재현** 단일 과제에서 4스텝 0.5점과 1스텝 0점을 확인했다. 비공개 평가 비교의 리플레이에서 실패 단계 하나를 골라 로컬에서 재현하고, 같은 동작을 완수한 시연과 비교해 갈림 지점의 영상 시각·판정을 기록한다. 연구일지의 파인튜닝 계획
- **오늘 2번째 · 노란 블록 쌓기 후보** 43.33% 기준 이미지를 출발점으로, 노란 블록을 빨간 블록 위에 쌓으라는 자연어 지시에만 π0.5를 적용한다. 팀의 앞선 공식 RoboLab 표준과 오늘의 비공개 평가 양쪽에서 이 과제는 기존 분기 0점, π0.5 1점이었다. 공식 표준 50개 중 이 한 장면에서만 0점이 1점으로 바뀐다고 가정하면 210개 종합 기대 차이는 약 +0.48%p다. 실제 재실행에서는 초기 상태와 다른 과제 점수가 달라질 수 있다. 비공개 비교와 영상 근거
- **2번째 사용 판단** 미사용 장면 두 회차에서 기준 대비 순이득과 기존 성공 보존을 확인한다. 두 정책을 담은 단일 이미지로 24GB·네트워크 차단·동시 12세션에서 관측 전송 포함 15초 초과가 없는지 측정한다. 같은 조건의 네 부문 가중 점수가 기존 최고를 넘어야 사용한다. 먼저 나온 FLUX 종합이 43.33%보다 높으면 그 결과도 비교 기준에 포함한다. 오늘 검증이 끝나지 않으면 후보 접수를 이월한다. 기존 제출 기준
- **오늘 3번째 · 검증된 최고 이미지 복구용** 앞선 공식 결과가 확정된 뒤 제출 시각 순으로 마지막 유점수 이미지와 최고 점수 이미지를 비교한다. 마지막 유점수가 최고보다 낮으면 최고 digest로 한 번 복구 접수하고 새 점수를 확인한다. 현재 복구 기준은 `7779620e87e38fda`(43.33%)이다. 앞선 실행이 무점수여서 기존 최고가 그대로 마지막 유점수이거나 새 후보가 최고를 경신하면 복구할 필요가 없다. 2번째 후보가 준비되지 않고 FLUX만 열세 유점수를 받았다면 다음 한 번을 복구에 사용한다. 기준 이미지와 digest · 최종 제출 규칙
- **12/6 09:00 KST 한도 초기화 전** 남은 횟수와 마지막 유점수 ID를 기록한다. 대기 중인 결과가 있으면 이월하고, 동시 접수로 마지막 제출 순서가 달라지는 일을 피한다. 일일 한도 공지
- **학습용 디스크 확보** DROID BF16 정책 12.94 GiB, 영상 VAE 2.34 GiB, 텍스트 인코더 두 파일 8.27 GiB로 가중치만 약 23.54 GiB다. 21:14 KST에 재생성 가능한 모델·도구 캐시를 정리해 여유 공간을 13.67 GiB에서 28.76 GiB로 늘렸다. 가중치 적재 후 예상 여유는 5.22 GiB이며 데이터·체크포인트 경로 쓰기를 확인했다. 변환 데이터와 체크포인트 예상 크기까지 더한 뒤, 보존할 실험 자료를 옮길 볼륨 또는 추가 학습용 볼륨을 지정한다. 대상 경로에서 필요한 여유 용량과 쓰기 권한을 모두 확인하면 완료로 표시한다. DROID 가중치 · 공용 인코더

### 12월 6일 · FLUX 비공개 4과제 비교

1스텝과 4스텝은 한 요청에서 로봇의 동작을 생성하는 추론 단계 수다. 두 모델 모두 FP8r 양자화를 사용하며, 각각 전용 체크포인트 `sd-fp8r`와 `gd-fp8r`를 사용한다. 전날 녹색 물체 집기 실험에서 첫 호출 이후 응답시간 중앙값은 1스텝 0.323초, 4스텝 1.159초로 1스텝이 약 72% 짧았다. [이미지 설정](../docker/flux-fp8r/Dockerfile) · [12월 5일 단일 과제 측정](flux-latency-review-2026-12-05.md)

4스텝(`60ccd110b4f91c89`)과 1스텝(`5aaa282a4dbf7c03`)을 같은 시드의 RoboLab 네 과제에서 각각 한 번씩 평가했다. 양쪽 모두 4/4회 채점됐다. 평균 부분 점수는 각각 12.5%, 37.5%였다.

| 과제 | 4스텝 | 1스텝 |
|---|---:|---:|
| 바나나 상자에 넣기 | 0 | 1 |
| 녹색 물체 집기 | 0.5 | 0 |
| 그릇 선반 위에 놓기 | 0 | 0 |
| 머그 모두 바로 세우기 | 0 | 0.5 |

이 표본에서는 1스텝이 바나나와 머그에서, 4스텝이 녹색 물체 집기에서 앞섰다. 과제당 한 에피소드씩 측정했으므로 다른 초기 장면에서도 같은 점수 차이가 유지되는지는 추가 검증이 필요하다.

호출별 왕복 시간 중앙값과 최댓값은 4스텝 60회에서 1.147초·6.254초, 1스텝 81회에서 0.319초·5.430초였다. 기록된 호출 모두 15초 이내였으며, 공식 12세션 조건에서 재현 여부는 미확인이다. 두 실행 전후 계정 잔액 차이는 1.7868크레딧이고 정산 후 가용 잔액은 43.5860, 예약액은 0이다. 원자료는 `~/demo_gen/robolab_dec06/flux-sample4/`에 보관했다.

### 12월 6일 · FLUX 응답 기한 초과 원인 분석 (Devin)

공식 제출 두 건(`3808a9d88bb50fdf` 4스텝, `45a93b7f36a080d2` 1스텝)과 비공개 12과제(`704a196dd98db875`)가 `latency_budget_exceeded`로 끝난 원인을 서빙 코드에서 추적했다. 아래 원인은 코드와 기존 측정값으로 추론한 것이며, 실패 실행의 호출별 `queued` 시간으로는 아직 확인하지 않았다.

**구조.** 이미지는 `--offload_text_encoder=True`로 실행한다. flux-action(`aea7863`)의 `FluxActionPolicy._contexts`는 지시문 캐시에 없는 지시가 오면 텍스트 인코더(8.9 GB)를 GPU로 옮겨 인코딩하고, CPU로 되돌린 뒤 `torch.cuda.empty_cache()`를 실행한다. Positronic `ModelServer`는 모든 세션의 추론을 작업 스레드 하나에서 차례로 처리한다. 공식 15초에는 이 대기 시간이 포함된다.

**측정값과의 대조.**

- 비공개 단일 과제의 첫 호출은 4스텝 6.423초, 1스텝 5.637초였다. 차이 0.79초는 이후 호출 중앙값의 차이(1.159 − 0.323 = 0.84초)와 비슷하다. 첫 호출의 약 5.3초는 스텝 수와 관계없는 지시문 인코딩 비용이다. 1스텝 공식 제출도 같은 이유로 실패했다.
- 12월 6일 4과제 비교의 최대 왕복 시간 6.254초·5.430초도 첫 호출 값과 같다. 지시 4개에서 대기 누적(약 22초)이 보이지 않았으므로, 이 실행에서는 세션이 한 서버를 동시에 쓰지 않았을 가능성이 크다.
- 서로 다른 새 지시 3개가 거의 동시에 오면 3 × 5.6초 ≈ 17초로 제한을 넘는다. 12세션이 함께 시작하면 마지막 세션은 약 70초를 기다린다. `robolab.subset_12`는 12과제의 지시가 모두 다르다.
- 4스텝은 캐시가 찬 뒤에도 12 × 1.16초 ≈ 14초로 제한에 가깝다. 1스텝은 12 × 0.32초 ≈ 3.8초다.

**수정안.** `docker/flux-fp8r`에 시작 단계 캐시 적재를 추가했다. 서버가 접속을 받기 전에 `/opt/flux-prompts.json`의 지시문을 16개씩 묶어 한 번에 인코딩한다. 인코더는 이 동안만 GPU에 두고 다시 CPU로 내린다. 같은 지시문의 인코딩 결과를 미리 만들 뿐이므로 행동 출력은 바뀌지 않는다. 기본 체크포인트는 정상 상태 지연이 낮은 1스텝(`sd-fp8r`)으로 바꿨다.

- 지시문 목록은 `scripts/collect_flux_prompts.py`로 만든다. JSON의 `instruction`·`instruction_variants`·`language_instruction`·`prompt`·`task` 값과 한 줄에 하나씩 적은 텍스트 파일을 읽는다. 공백이 없는 값(과제 클래스 이름)은 제외한다.
- 캐시는 256개를 넘으면 전부 비워지므로 목록은 230개로 제한한다. 목록에 없는 지시는 여전히 약 5초가 걸린다. 결선 비공개 재평가의 지시가 다르면 다시 기한을 넘길 수 있다.
- FLUX의 MolmoSpaces 점수는 한 번도 측정하지 않았다. 공식 점수가 43.33%보다 낮으면 그 제출이 마지막 유점수 제출이 되므로 같은 날 복구 제출이 필요하다.

실행 순서는 [12월 6일 액션플랜](superpowers/plans/2026-12-06-daily-actions.md)의 「FLUX 응답 기한 수정안 · 제출」에 적었다.

### 12월 6일 · FLUX 1스텝 지시문 캐시 12과제 결과

비공개 실행 `434f2411cf300e4f`는 12/12회 채점됐다. 평균 부분 점수 34.72%, 완전 성공 2/12. 12개 에피소드의 왕복 지연 239건은 중앙값 0.316초, 최대 0.852초였고 15초 초과는 0건이었다. 캐시 목록은 193개이며 수집된 정책 로그에서는 실제 적재 개수가 확인되지 않았다. 실행 전후 계정 차감 2.3272크레딧, 정산 후 잔액 41.2588크레딧이다.

머그 바로 세우기는 ⅔점으로 기존 분기 0점, π0.5 ⅓점보다 높았다. 바나나 상자 넣기는 앞선 4과제 표본의 1점에서 이번에는 0점이었다. 기존 분기와 π0.5의 12과제 평균은 각각 38.89%·62.50%였다. 각 과제의 새 초기 장면에서 재측정하고, 실제 공식 동시 부하 통과 여부는 별도로 판단한다. 원자료는 `~/demo_gen/robolab_dec06/flux-prewarm/`에 있다.

---

### 12월 6일 · 09:54 KST FLUX 1스텝 캐시 이미지 공식 제출

공식 평가 `competition.sim_stage_2_v5`에 비공개 12과제를 마친 이미지를 제출했다. 1스텝 체크포인트로 매 호출의 추론 시간을 줄이고, 서버 시작 시 지시문을 미리 인코딩해 첫 요청의 지연을 줄이는 구성이다. 이번 공식 평가에서는 15초 응답 기한 준수 여부와 네 부문 점수를 확인한다. 09:57 KST 조회 시 실행 중이며 최종 점수는 대기 중이다.

- 제출 ID `7e7142d867c3664c`
- 이미지 digest `sha256:0c4c745622f812a4542cfdf9224185427237b7768929a311bec0eb63d963c04f`
- 트랜잭션 키 `opg-flux-sd-fp8r-prewarm-0c4c745622f8`

### 12월 6일 · 캐시 적용 전후 동일 지시문 비교

10:22 KST에 비공개 1스텝 실행 두 건의 에피소드별 지시문(`eval.instruction.parquet`)으로 같은 과제를 연결하고, 각 실행의 `timing.jsonl`에서 호출 왕복 시간을 집계했다. 단위는 ms이며 반올림했다.

| 과제 | 첫 호출 · 캐시 전 | 첫 호출 · 캐시 후 | 후속 중앙값 · 전 | 후속 중앙값 · 후 |
|---|---:|---:|---:|---:|
| 머그 바로 세우기 | 5,430 | 314 | 318 | 316 |
| 녹색 물체 집기 | 5,150 | 318 | 318 | 318 |
| 바나나 상자 넣기 | 5,160 | 313 | 319 | 315 |
| 그릇 선반 놓기 | 5,127 | 314 | 319 | 317 |

네 과제에서 줄어든 시간은 주로 첫 호출에 집중됐다. 실행 ID는 캐시 전 `5aaa282a4dbf7c03`, 캐시 후 `434f2411cf300e4f`다. 머그·녹색 블록·바나나 상자는 두 실행의 초기 물체 위치 차이가 최대 0.000000239m였으며 방향이 일치했다. 세 과제의 15개 에피소드는 0.10초의 7축 관절값도 일치했다. 그릇 선반의 배치, 정책 난수 및 동시 요청 조건은 별도 검증 대상이다. [실패 단계와 초기 물체 배치](flux-replay-stages-2026-12-06.md)

**비공개 평가의 실제 동시 요청 수.** 12개 타이밍 파일에서 각 요청의 전송~응답 구간을 같은 시각 축에 놓았다. 캐시 적용 후 239회 중 요청 시작 순간 진행 중인 호출 수(자기 자신 포함)는 1개 195회, 2개 38회, 3개 6회였고 최댓값은 3개였다. 캐시 전 4과제 비교의 최대 중첩도 1스텝 3개, 4스텝 2개였다. 비공개 12과제 완주는 복제본 한 대의 동시 12세션 통과 근거로 쓰기 어렵다. 플랫폼의 기록 시각을 기준으로 계산했으며 요청별 복제본 배치는 확인되지 않았다.

### 12월 6일 · 빨간 머그 성공 동작 대조

FLUX가 다중 머그 지시에서 빨간 머그를 접촉하지 못해, 팀의 과거 공식 RoboLab 표준 중 빨간 머그 하나를 세우라는 지시를 따로 조사했다. `ReorientRedMugTask` 만점 2회에서 지시문과 파지·세우기 판정의 최초 시뮬레이션 시각을 확인했다.

| 제출 ID | attempt | 첫 파지 | 첫 세우기 |
|---|---:|---:|---:|
| `5809af64ff081c89` | 36 | 11.70초 | 30.17초 |
| `6447053d8f86c5e3` | 45 | 3.23초 | 28.83초 |

두 회차의 세 카메라와 파지·세우기 신호 등 26개 원본 파일을 `~/demo_gen/flux_lora/data/red-mug-reference/`에 보존하고 각 manifest에 SHA-256과 출처를 기록했다. 두 회차는 단일 머그 과제의 참조 동작이다. 다중 머그 지시에서 다음 물체로 넘어가는 능력은 별도 과제에서 평가한다. [FLUX의 다중 머그 실패 단계](flux-replay-stages-2026-12-06.md)

### 12월 6일 · 로컬 병렬 검증

- **노란 블록 후보.** 개발 시드 12060에서 11개 물체의 초기 자세, 관절·그리퍼가 일치했다. 기존 MolmoAct2 경로 0점, π0.5 단독 1점이었다. 단일 이미지 1호(52.11GB)는 A5000에서 π0.5·MolmoAct2·MolmoBot 순차 호출에 각각 0.178초·0.335초·6.080초가 걸렸다. 혼합 12세션에서는 15초 시간 초과가 발생했다. [검증 장면과 이미지](yellow-route-2026-12-06.md)
- **FLUX 학습.** 별도 A5000에서 흰 머그 쌓기 성공 시연의 연속 288개 명령을 변환했다. 그중 행동 32개로 DROID BF16 LoRA 한 스텝을 수행해 최대 15,925.52MiB를 사용했고, 새 프로세스에서 어댑터 642개 텐서의 복원을 확인했다. 독립 장면의 성능은 아직 미측정이다. [학습·저장·복원 실측](flux-lora-smoke-2026-12-06.md)

- **11:00 KST · 노란 블록 2호 검증.** 서로 다른 두 미사용 배치에서 기존 모델이 0점이었던 노란 블록은 2호에서 각각 1점이었고, 겨자는 양쪽에서 1점을 유지했다. 블록 단위 CPU 오프로딩으로 A5000에서 12세션 왕복 지연을 다시 측정했다. 혼합 호출 36회 최대 6.114초, MolmoAct2 전용 호출 36회 최대 13.233초, 전체 72회 중 기한 초과 0회. 실제 2호를 비공개 RoboLab 12과제로 검증한다. [미사용 장면과 2호 이미지](yellow-route-2026-12-06.md)

### 12월 6일 · 공식 FLUX 210회 결과와 복구 접수

11:28 KST에 공식 FLUX `7e7142d867c3664c`가 210/210회 채점됐다. MolmoSpaces 표준 20.00%, lab 16.36%, RoboLab 표준 41.99%, lab 29.09%, 종합 26.67%. 기존 최고 43.33% 대비 원점수 차이 −16.67%p였다. RoboLab 표준은 +18.00%p지만 다른 세 부문에서 손실이 발생했다. 액션플랜에 따라 11:28 KST에 기존 최고 이미지를 공식 평가에 복구 접수했다. ID `2792eb942c50c57c`, digest `sha256:b679f1d95038036bb4ac474d1c3ff677c55f12b3aaa2259938d13696f4dff53a`. [FLUX 공식 결과](stage2-7e7142d867c3664c.md)

### 12월 6일 · 병렬 실험 판정과 12월 7일 인계

- **노란 블록 2호.** 비공개 12과제 40.28%(기준 38.89%), 완전 성공 3/12로 동률. 노란 블록 0→1, 큐브 통 정리 ⅔→0, 작은 버터 1→0이 관찰됐다. 이 실험 단독 차감은 2.215667크레딧이었다. 기준과 후보 간 성능 차이를 다시 확인할 두 회귀 과제와 큐브 파생 후보를 내일 계획에 남겼다. [12과제·정산](yellow-route-2026-12-06.md) · [파생 비교](route-extensions-2026-12-06.md)
- **머그·바나나.** 독립 두 배치에서 BF16 원본 대 LoRA 8회, 기존 분기 대 SD BF16 1스텝 8회를 모두 채점했다. 매 비교의 각 모델은 머그 0/2·바나나 2/2로 동점이어서 공식 승격을 보류했다. 두 번째 배치 머그의 하위 점수 개선은 별도로 보존했다. [LoRA와 SD 비교](flux-lora-smoke-2026-12-06.md)
- **FP8r 호환 서버.** Positronic 세션 상한 1·4·12 실험 36/36회 채점, 관측된 호출 202회 모두 15초 이내, 실비 합계 0.358000크레딧. 복제본 식별 및 동기 송신이 가능한 호환 GPU 접근은 남은 조건이다. 모든 비공개 실험 정산 후 가용 크레딧 38.685167, 예약 0. [부하 실측](flux-private-session-limits-2026-12-06.md)
- [내일 액션플랜](superpowers/plans/2026-12-07-daily-actions.md)은 서울 자정 시작을 위해 작성했다. 23시 일일 마감은 기존 자동화가 별도로 기록한다.

### Devin 제안 4: 노란 블록 2호를 RoboLab 전체 π0.5 분기로 넓히기 (12-06 18:40 KST 검토)

FLUX 공식 결과(`7e7142d867c3664c`)와 복구 제출(`2792eb942c50c57c`) 중간 결과를 검토하고 받은 제안이다. 예상 점수는 기존 공식 점수를 그대로 재현한다고 가정한 산술값이며 측정하지 않았다.

| 공식 RoboLab | 표준 | lab | RoboLab 합 |
|---|---:|---:|---:|
| π0.5 (12-04 `c8c6e43fb08cd62`) | **44.08%** | **50.91%** | **47.66%** |
| FLUX (12-06) | 41.99% | 29.09% | 35.03% |
| 기존 분기 (12-04 `7779620e87e38fda`) | 23.99% | 45.45% | 35.23% |

- FLUX 캐시 이미지는 공식 8,388회 호출 모두 응답했다. 기한 문제는 해결됐지만 MolmoSpaces가 표준 20.00%·lab 16.36%로 낮아 단독 제출 후보에서 뺀다.
- 노란 블록 2호는 π0.5를 담은 단일 이미지(52.1GB, GPU 최대 20,012MiB)다. 분기 조건만 넓히면 [제안 3](#devin-제안-3-robolab-전체를-π05로-보내는-시뮬레이터-단위-분기-12-06-0140-kst-검토)을 실행할 수 있다. 지시문 세 개만 바꾸는 현재 조건의 기대 이득은 약 +0.48%p다.
- 시뮬레이터 단위 분기의 예상 Total은 45.4~49.6%다(MolmoSpaces 기존 분기 47.6 / 51.4%, RoboLab π0.5 43.1 / 47.7%). 현재 최고는 43.33%, 24위는 44.60%다.
- 같은 이미지의 복구 제출에서 MolmoSpaces lab이 33/55 → 30/55로 변했다. 같은 이미지라도 Total이 2~3%p 흔들릴 수 있다.

**구현 (`docker/yellow-route`)**

- `route.use_pi(task, descriptor)`는 descriptor에 `robolab`이 들어 있으면 π0.5를 고른다. descriptor가 비면 기존 노란 블록 지시 규칙으로 돌아간다.
- `MolmoAct2ObservationCodec`은 이미지·상태·지시만 넘겨 descriptor가 서버에 오지 않는다. `RoutingObservationCodec`이 harness 관측의 `descriptor`를 함께 넘기고, 서버는 세션마다 첫 호출에서 descriptor·이미지 크기·선택 경로를 한 줄씩 로그에 남긴다.
- 클라이언트가 descriptor를 실제로 보내는지와 결선에서 빈 문자열로 바뀌는지는 확인하지 않았다. 로그에서 descriptor가 비어 있으면 동작은 현재 2호와 같다. 그 경우 이미지 크기로 구분하는 규칙을 추가한다.

**검증 순서**

1. 로컬 RoboLab과 MolmoSpaces에서 한 에피소드씩 실행해 로그의 descriptor와 경로를 확인한다.
2. MolmoSpaces 12세션 동시 응답을 다시 잰다. 2호는 MolmoAct2 텍스트 블록을 CPU에서 불러와 12세션 모두 이 경로일 때 최대 13.233초였다.
3. 비공개 `robolab.subset_12`에서 π0.5 단독 0.6250 재현을 확인한 뒤 공식 제출한다. 점수가 기존 최고보다 낮으면 같은 날 복구 제출한다.

### 종합 전략 제안: 결선 진출·실물 우승을 위한 최고 모델 구축안 (12-06 18:47 KST 검토)

연구일지 전체 기록과 [12월 7일 액션플랜](superpowers/plans/2026-12-07-daily-actions.md), [노란 블록 2호 검증](yellow-route-2026-12-06.md), [FLUX 공식 결과](stage2-7e7142d867c3664c.md), [FLUX LoRA 스모크](flux-lora-smoke-2026-12-06.md)를 종합해 남은 7일(마감 12-14 08:59 KST) 동안 적용할 최고 모델 구축 전략을 정리한다. 아래 예상 점수(`48.5~49.6%`, `52~58%`)는 기존 공식 기록이 재현된다고 가정한 산술 추정·목표치이며 미측정이다.

**1. 현재 진단: 격차와 성공·실패 패턴**

| 부문 (비중) | 현재 최고 (`7779620e`) | 팀 보유 모델별 최고 실측 | 10위권 수준 | 핵심 병목 |
|---|---:|---:|---:|---|
| MolmoSpaces 표준 (50) | 42.00% | MolmoBot 42.00% | ~50%+ | 열기 0/4, 놓기 14/24 실패 |
| MolmoSpaces lab (55) | 60.00% | MolmoAct2 5스텝 61.82% | ~70% | 서랍·복합 조작, 추론 속도 민감 |
| **MolmoSpaces 합계** | **51.43%** | — | **60.95%** | 격차 **−9.52%p** |
| RoboLab 표준 (50) | 23.99% | **π0.5 44.49%** / FLUX 41.99% | ~50%+ | 최대 약점 (−20%p 손실 중) |
| RoboLab lab (55) | 45.45% | **π0.5 50.91%** | ~55%+ | π0.5로 즉시 +5.5%p 여지 |
| **RoboLab 합계** | **35.23%** | **π0.5 47.66%** | **53.69%** | 격차 **−18.46%p** |
| **Total (210)** | **43.33% (25위)** | 조합 추정 ~49.5% | **57.32% (10위)** | 격차 **−13.99%p** |

- **효과가 검증된 레버(학습 0스텝, 일반화 높음):** 추론 속도 단축(`MolmoAct2 num_steps=5`, +3.5%p), 지시문 보강+과제군 분기(`MolmoBot`+범용 놓기 문구, MolmoSpaces 표준 20→42% / Total 43.33%), 3모델 단일 이미지 패키징([yellow-route Dockerfile](../docker/yellow-route/Dockerfile): 52.1GB, VRAM 최대 20,012MiB).
- **역효과·한계가 확인된 방향:** 전역 가중치 파인튜닝(π0.5 10~224개 시연 → lab 붕괴 Total 3.45%, MolmoBot 80스텝 → 집기 4/6→2/6, FLUX LoRA → 0.500 동점·지연 증가), 단일 지시문 하드코딩 분기(보드 +0.3~0.5%p, 비공개 재실행·실물 기여 0), FLUX 1스텝 FP8r 단독 편입(MolmoSpaces 16~20%, 프롬프트 캐시 미스 시 ~5.3초 지연으로 비공개 15초 초과 위험).

**2. 최고의 모델을 위한 5가지 핵심 제안**

1. **[최우선 · 예상 +5~6%p] RoboLab 전체 π0.5 통합 + `block-offload` 속도 결함 수정**
   - **결함:** 기존 분기(`7779620e`)의 MolmoAct2 호출 중앙값은 0.360초였으나, 노란 블록 2호([yellow_server.py](../docker/yellow-route/yellow_server.py))는 MolmoAct2 텍스트 블록을 CPU에서 매 호출 스트리밍(`cpu_offload`)해 지연이 **1.102~1.166초(3.2배)**로 증가했고, 12세션 MolmoAct2 집중 부하에서 최대 **13.233초**까지 올라갔다. 대회 MIG 1/4 슬라이스에서 15초 초과 위험과 MolmoSpaces 점수 하락(추론 중 시뮬 시계 경과)을 유발한다.
   - **해결:** (A) **시뮬레이터 단위 Lazy GPU 상주 전환(권장)** — 평가가 `molmo.*`와 `robolab.*`로 분리 실행되므로 Molmo 모드에서는 π0.5를 CPU로 내리고 `MolmoAct2+MolmoBot`만 GPU 상주(0.36초 유지), RoboLab 모드에서는 Molmo 계열을 파킹하고 `π0.5`만 GPU 상주(0.18초 유지). 전환 포함 1회 호출 < 10초를 검증한다. 또는 (B) VLM/LLM 선형층 Weight-only INT8 양자화로 CPU 오프로딩 없이 3모델 동시 GPU 상주.
   - **기대 산술치:** MolmoSpaces 51.4% 유지 + RoboLab 47.7% → **예상 Total 48.5~49.6%**.

2. **[결선 생존 필수] `descriptor=""` 무력화 대비 분류기 + 실물 Franka 기본 정책 설계**
   - [12월 2일 공지](2026-12-02-simulator-updates.md#플랫폼-정정과-적용-대기-사항)에 따라 `descriptor`가 실물과 같은 빈 문자열(`""`)로 바뀔 예정이다. 현재 [route.py](../docker/yellow-route/route.py)는 `descriptor`가 비면 노란 블록 3문장만 π0.5로 보내고 나머지는 Molmo 계열로 폴백해, 비공개 재실행·실물 결선에서 RoboLab·실물 이득이 사라진다.
   - **3단계 방어선:** (1) `descriptor`에 `robolab`/`molmo` 포함 시 즉시 분기, (2) `descriptor`가 비면 첫 호출 로그로 실측한 **카메라 해상도·종횡비·상태 범위** 차이로 시뮬레이터 구분 규칙 적용, (3) MolmoSpaces로 명확히 판별되지 않는 미지의/실물 DROID 관측은 MolmoSpaces 전용 놓기 문구를 붙이지 않고 범용성이 검증된 **π0.5 DROID**를 기본 경로로 사용한다.

3. **[미개척 고효율 레버 · 목표 +2~4%p] π0.5 DROID 추론 최적화 (학습 0스텝)**
   - 팀 최고 RoboLab 모델인 π0.5는 추론 설정을 한 번도 튜닝하지 않았다. (1) flow-matching `num_steps`(기본 10 → 5~7) 및 `open_loop_horizon`(청크 길이) 탐색, (2) 현재 [pi_worker.py](../docker/yellow-route/pi_worker.py)가 `obs['images'][0]`만 사용하고 `EXTERIOR_IMAGE_2`를 버리는 문제 점검(2외부카메라 동시 입력 가능 여부 또는 좌우 시점 스왑 대응 확인), (3) [yellow_server.py](../docker/yellow-route/yellow_server.py)의 그리퍼 이진 임계값(`> 0.5`)과 `strict_v1` 손 떼기 정합성 확인을 `robolab.subset_12`와 로컬 Isaac Sim에서 검증한다.

4. **[MolmoSpaces 51% → 58%+ 공략 · 목표 +3~5%p] 지시문 증강 확장 + 정책 독립적 '빈 파지 1회 재시도'**
   - **지시문 증강 확장:** 현재 MolmoSpaces 표준의 열기(Open)는 0/4, 집어서 놓기는 14/24 실패다. 단순 집기 놓기 문구 추가와 같은 방식으로, 열기(손잡이 파지·당기기 명시)와 목적지가 있는 Hard 놓기 프롬프트 후보 3~5개를 짝지은 McNemar 검정으로 선별한다.
   - **빈 파지 감지·1회 재접근 래퍼:** 12월 5일 `reobserve`는 청크 단축만 수행해 순이득이 0이었다. 대신 닫기 명령 후 연속 3~5스텝 동안 그리퍼가 완전 닫힘 문턱(표준 > 0.95; 단 `MolmoSpaces lab`의 0.90 변경 주의)에 도달해 물체 저항이 없으면 **그리퍼 열기 + EE 4~6cm 수직 후퇴** 복구 청크를 에피소드당 최대 1회 삽입한다. 가중치 무수정이라 lab 회귀 위험이 낮고 실물 Franka에도 이식 가능하다.

5. **[FLUX·파인튜닝 위치 고정]**
   - [FLUX LoRA 문서](flux-lora-smoke-2026-12-06.md#미사용-장면과-다음-검증)에서 확인됐듯 기존 FLUX 공식 제출은 `droid`(첫 외부 영상 복제)와 1스텝을 썼다. 단, 55GB/24GB/캐시 미스 15초 위험 때문에 당장 3모델 통합 이미지에 섞지 않고, 제안 1~4로 50%+를 확보한 뒤 여유 크레딧으로만 `droid_3cam` 1·4스텝의 `robolab.subset_12` 성능을 참고 검증한다.
   - 남은 기간 전역 파인튜닝은 중단한다. 불가피하게 학습이 필요하면 현재 0% 과제군(예: Open/Close)에만 격리된 어댑터를 별도 분기로 붙인다.

**3. 12월 7일 액션플랜 우선순위 재정렬**

| 기존 [12월 7일 액션플랜](superpowers/plans/2026-12-07-daily-actions.md) 항목 | 권장 조치 | 이유 |
|---|---|---|
| RoboLab 전체 π0.5 분기 (제안 4) | **최우선 상향 + 속도 수정 필수** | 즉시 +4~6%p 기대, 일반화 가능. `block-offload` 1.17초→0.36초 복원 선행 필수 |
| 큐브·바나나 1지시 분기 비교 | **중단(보류)** | RoboLab 전체 π0.5 분기에 자동 포함됨 |
| 노란 블록 2호 개별 손실 2건 재현 | **원인 전환** | `block-offload` 지연(0.36→1.17초)이 유력 원인이며 전체 π0.5 전환 시 해소 |
| FLUX 적용 지시 1개 좁히기 / 머그 LoRA | **중단(보류)** | 단일 이미지 크기·지연 위험 대비 비공개 평가 기여도 낮음 |
| 복구 제출 `2792eb942c50c57c` 확인 | **유지 (필수)** | 마지막 유점수 제출 상태 및 분산 폭 확인 |

**4. 남은 7일 로드맵 · 오피스아워 질문 · 크레딧(38.69) 배분**

- **12-07 19:00 KST 오피스아워 확인 질문 3가지:** (1) `descriptor=""` 전환의 마감 전 Stage 2·비공개 재실행 적용 시점, (2) 실물 Franka ZED 카메라 해상도·JPEG 전송 및 `policy_preset` 동작, (3) 비공개 재실행의 4부문 구성 비율 동일 여부.
- **12-07 (월):** `descriptor`·해상도 실측 + 무관측 백업 분류기 구현, Lazy GPU 파킹(또는 INT8)으로 MolmoAct2 0.36초 복원 + 12세션 부하 통과 후 `robolab.subset_12` 1회(~2.2크레딧) 거쳐 **3모델 통합 v1 공식 제출** (목표 48~50%).
- **12-08 (화):** v1 결과 확인 후 **π0.5 추론 튜닝**(`num_steps`, 청크, 2카메라)을 `subset_12` 2~3회(~6.5크레딧)로 선별해 1~2회 공식 제출.
- **12-09 (수):** **MolmoSpaces 프롬프트 확장**(Open/Hard 놓기) + **빈 파지 1회 재시도 래퍼** 로컬 50장면·RoboLab 검증 후 단계적 제출 (목표 52~55%).
- **12-10 (목):** 검증된 요소 통합 **vFinal** 2회 반복 제출로 분산·안정성 확인 (목표 55~58%). 여유 시 FLUX `droid_3cam` 단발 확인(~3크레딧).
- **12-11 (금):** 보존한 **14크레딧**으로 **실물 Franka 로봇 1회 점검**(`robot.yaml`) 실행 후 실물 결함만 패치 제출.
- **12-12 (토) ~ 12-13 (일):** 12-12 내부 마감(최고 검증 digest가 마지막 유점수 제출인지 확인·필요 시 복구), **12-13 새 실험 금지**, 12-20 마감 오픈소스 write-up(\$1,500) 초안 작성.

### 12월 6일 · Devin 제안 4 실제 입력 검증

- 명시적인 MolmoSpaces 식별자가 노란 블록 지시보다 우선하도록 수정했다. 진단 이미지 `sha256:7f5b4b2d2a0fd74dfc29eb32fa1d2f3aca3e809d0829b3632d4f79938784da2b`로 공식 복구 평가 4부문의 처음·중간·마지막 총 12장면을 대조했다. 식별자는 전부 비어 있었고 RoboLab 6개 지시 모두 기존 경로를 선택했다. 각 부문 1개씩 실제 영상·지시·관절·그리퍼를 재생한 네 세션의 서버 로그도 같은 결과였다. 전송 시 영상 축소 후 MolmoSpaces lab과 RoboLab 두 부문은 모두 640×360이어서 해당 크기만으로 구별할 수 없다.
- 24GB A5000에서 12개 동시 세션 × 3라운드의 최대 왕복시간은 혼합 경로 6.423초, MolmoSpaces 지정 10.166초였다. 72건 중 오류와 15초 초과는 없었다. 같은 로컬 MolmoSpaces 표준 연습 5장면에서 기존 최고 digest는 5/5, 후보는 3/5였다. 최초 시뮬레이터 상태는 다섯 쌍 모두 일치했다. 서랍 닫기(97)와 집기(345)에서 성공을 잃었다. MolmoSpaces lab 검증은 공식 리플레이 입력 재생까지다.
- 공식 전체 RoboLab 분기와 기존 성공 보존 기준을 충족하지 못해 이 digest는 공식 제출을 보류한다. 비공개 RoboLab 12과제 `7f9278c7ba8b17e3`은 순수 π0.5의 62.50%와 별도로 비교한다. 이 평가의 점수만으로 공식 입력 오분기를 해소할 수 없다. [당일 실행 기록](superpowers/plans/2026-12-06-daily-actions.md#pr-6-통합-후보-검증-및-제출-판단)

## 2026-12-06 연구 마감

<!-- daily-close:2026-12-06 -->

[당일 액션플랜](superpowers/plans/2026-12-06-daily-actions.md)

**완료 기록 · 30개**

- **FLUX 1스텝 공식 제출** — 00:05 접수. 제출 ID `45a93b7f36a080d2`, digest `sha256:abae2457545e911bbe288fbd76c5dde3a722381c978121935d277b28ecb2aa9b`. 00:23:16에 응답 기한 초과로 종료돼 네 부문 모두 채점 0건이었다.
- **제출 한도 확인** — 09:00 KST 초기화 전 3회 중 2회 사용, 잔여 1회. 진행 중인 공식 평가는 없다.
- **최고 이미지 복구 판단** — FLUX 4스텝과 1스텝이 모두 무점수여서 마지막 유점수 제출은 기존 최고 `7779620e87e38fda`(43.33%)다. 복구 제출은 생략했다.
- **순위 기준 기록** — 00:53 KST Combined 보드에서 OPG는 59팀 중 25위다. 목표는 24위 44.60%(+1.27%p), 20위 48.51%(+5.18%p), 10위 57.32%(+13.99%p) 순이다. 210개 중 한 장면의 0→1은 약 +0.48%p이며, 10위와의 격차는 약 29.4개 만점 에피소드에 해당한다. MolmoSpaces·RoboLab 점수는 OPG 51.43%·35.23%, 10위 팀 60.95%·53.69%였다. 공식 보드
- **서버 자원 확인** — 00:56 KST A5000 두 장의 가용 VRAM은 23,971·24,100 MiB, 디스크 여유는 71.37 GiB였다.
- **검증 장면표 작성** — 기준 digest와 개발 시드 12060, 미사용 검증 시드 12061·12062를 고정했다. 개발 노란 블록은 처음 물체 11개 자세·7축 관절·그리퍼가 일치했고 기준 경로 0점, π0.5 단독 1점이었다. 겨자 대조와 통합 이미지 미사용 회차 결과는 아래 두 회차 검증에 기록했다. 시드·점수표
- **첫 통합 이미지 제작** — 노란 블록 지시를 π0.5로 보내는 로컬 이미지 `phail-local/yellow-pi05:dec06` 빌드 완료. 이미지 ID `sha256:cd4ae64b5c4a4c2da8273386c9dd2c00c70cb495acc4f1cbc1f6827fd6cd4ef7`, 크기 52,107,432,210바이트. 24GB에서 세 경로의 실제 응답은 다음 항목에서 검증한다. 장면표 및 실측
- **10:38 KST · 24GB 적재 및 응답 확인** — RTX A5000 한 장에서 같은 통합 이미지의 순차 호출이 세 경로 모두 성공했다. 노란 블록 π0.5 0.178초, 겨자 MolmoAct2 0.335초, 컵 MolmoBot 전환 포함 6.080초. 로컬 호스트 메모리 한도 38GiB, CPU 14코어. 12세션 혼합 부하 결과는 별도 기록한다. 후보 검증
- **12:23 KST · 과제별 분기 비교** — 같은 새 초기 자세에서 큐브·바나나와 흰 머그 쌓기는 각 파생 이미지가 0/1→1/1로 개선했다. 겨자 대조(seed 12061)는 기준 1/1, 큐브 파생 1/1, 머그 파생 0/1이어서 머그 파생은 승격 보류. 큐브 파생도 한 장면의 이득이므로 추가 독립 배치에서 확인한다. 파생 이미지와 실측
- **11:00 KST · 노란 블록 후보 미사용 장면 두 회차 검증** — 12061·12062 양쪽에서 노란 블록 기준 0→2호 1, 겨자 기준 1→2호 1. 각 회차 순이득 +1, 회귀 0. 네 쌍 모두 초기 물체·관절·그리퍼의 최댓값 차이 0. 통합 이미지 단독 GPU 메모리 1초 표본 최대 20,012MiB. 장면별 검증표
- **10:25 KST · 실패 단계 대조** — 캐시 1스텝은 녹색 블록에 접촉하지 못했고, 머그 3개 중 2개를 세운 뒤 빨간 머그에 접촉하지 못했다. 바나나는 두 개를 잡고도 상자 투입 판정이 없었다. 통 정리 개발 회차 중 첫 방출이 있었던 7회에서 5회는 다음 목표 접촉이 없었고, 2회는 33.47초·10.73초 뒤 다음 목표에 접촉했다. 리플레이와 판정 시각
- **순위 격차 재산정** — 12:22 KST 공식 보드에서 OPG 25/59위, 43.33%. 24위 44.60%(+1.27%p), 20위 48.51%(+5.18%p), 10위 57.32%(+13.99%p). 새 후보의 비공개 RoboLab 차이 +1.39%p를 공식 표준 50개에 그대로 대입하고 나머지 160회의 기존 점수가 보존된다고 가정하면 종합 기여는 약 +0.33%p, 예상 43.66%. 네 부문 실측은 없고 두 과제 하락이 있어 순위 상승 근거로 삼기 어렵다. RoboLab 표준 50개에서 동시 개선한 다른 과제군도 별도로 기록했다. 공식 과제별 비교 · 공식 보드
- **비공개 12과제 평가** — 접수 ID `1fb9c0343913db11`의 12/12 채점·미채점 0. 2호 평균 40.28%, 기존 분기 38.89%, 순수 π0.5 62.50%. 2호와 기존 분기 모두 완전 성공 3/12. 노란 블록 0→1이었고 별도 두 과제에서 부분 점수가 하락했다. 기존과 점수가 달라진 5개 과제의 리플레이를 확보했다. 2호 단독 실비 2.215667크레딧, 동시 진행한 세션 상한 3건 실비 0.358000, 네 건 총 2.573667. 정산 후 가용 38.685167. 비공개 결과
- **10:41 KST · 2호 동시 응답 시험** — 후보 `phail-local/yellow-pi05:block-offload`, 로컬 이미지 ID `sha256:6469acdb5c8b3b26686a200169fb742fb5418c4f68a06ca5ce061a3b0e559dc2`로 복제본 한 대에서 외부망 차단·A5000 24GB·혼합 12세션 3회 측정. 36/36 응답, 왕복 중앙값 3.130초, 최대 6.114초, 15초 초과 0회. 모든 세션을 MolmoAct2로 보낸 별도 36회도 최대 13.233초로 15초 초과가 없었다. 단위 블록을 CPU로 옮기는 2호를 폐루프 검증에 사용한다. 검증 장면과 이미지
- **공식 제출 결정** — 노란 블록 2호는 공식 접수를 보류한다. 같은 두 미사용 장면의 노란 블록 개선과 겨자 보존, 12세션 지연 통과는 확인했다. 그러나 비공개 12과제는 성공 3/12로 기존과 같고, 큐브 통 정리 ⅔→0·작은 버터 1→0이 관찰됐다. 네 공식 부문의 기존 성공 보존 및 최고 경신이 확인되지 않아 남은 공식 1회는 보존한다. 이 두 과제의 동일 배치 재시험과 MolmoSpaces 회귀 확인을 다음 후보 결정 조건으로 남긴다.
- **01:08 KST · 비공개 크레딧 평가 2건 접수** — 주력 후보 제작과 병행해 공식 제출에 사용한 FP8r 이미지 두 개를 RoboLab 12과제 평가에서 각각 4개 표본, 시드 0으로 접수했다. 4스텝 `60ccd110b4f91c89`, 1스텝 `5aaa282a4dbf7c03`. 접수 직후 순번은 각각 2·3번이었다. 접수 전 잔액 45.3728, 합산 예약 2.1213, 예약 후 가용 43.2515크레딧이다.
- **01:40 KST · 비공개 4과제 비교·정산** — 각각 4/4 채점. 평균 부분 점수는 4스텝 12.5%, 1스텝 37.5%였다. 기록된 141회 호출 중 15초 초과는 0회였다. 합산 차감 1.7868크레딧, 정산 잔액 43.5860크레딧. 연구일지
- **12:17 KST · 점수 개선 실험 판정** — A5000에서 공식 지원 SD BF16 1스텝과 기존 최고 분기를 미사용 배치 42602·42603에서 비교했다. 8/8 채점, 두 정책 모두 바나나 2/2, 머그 0/2로 평균 0.500. 두 번째 배치 머그의 종료 하위 점수는 기존 0→SD ⅔였지만 첫 배치는 양쪽 ⅓이었다. 두 회차 모두 순이득 조건을 충족하지 않아 머그 전용 FLUX 분기를 채택하지 않았다. 로컬 시험은 동계열 BF16이고 FP8r의 미사용 장면 점수는 미측정이다. 실험 설정과 원자료
- **11:40 KST · 학습 효과 확인** — 타깃 BF16 어댑터와 원본의 미사용 2개 배치 × 머그·바나나 2과제 × 2정책, 총 8/8회 채점. 두 모델 모두 바나나 2/2·머그 0/2, 평균 0.500으로 동점. 두 번째 배치 머그의 종료 하위 점수는 0→⅓이었지만 바나나 투입 시각은 양쪽 배치에서 늦어졌다. 이 어댑터는 공식 승격 보류. 학습·폐루프 결과
- **흰 머그 시연 대조** — 세 영상의 순서(손목·외부1·외부2), 7축 절대 관절(rad), 그리퍼 0 열림·1 닫힘을 확인했다. 286개 명령과 영상 촬영 간격은 모두 66.67ms. 첫 그리퍼 닫기 4.10초, 접촉 4.17초, 쌓기 판정 22.17초. 정렬된 재생본은 `~/demo_gen/flux_lora/data/white-mug-alignment/grasp.mp4`.
- **11:40 KST · 시연 분할** — 흰 머그 기술시험 훈련 시연과 타깃 머그·바나나 학습 창을 분리했다. 학습에 쓰지 않은 충돌 검사 배치 42602(검증)·42603(최종)를 확보하고, 모든 기준/후보 쌍에서 처음 물체·관절·그리퍼 값 차이 0을 확인했다. 두 평가 배치 간 목표 XY 차이 최대는 머그 3.670cm·바나나 4.820cm. 분할과 원자료
- **학습 공간 확정** — 데이터·체크포인트 경로 `~/demo_gen/flux_lora/{data,checkpoints}`의 쓰기를 검증했다. 가중치 23.542GiB, 347프레임 3뷰 비압축 RGB 약 0.670GiB/회, rank 32 체크포인트 추정 약 2.039GiB/개. 측정 당시 공유 볼륨 여유 40.39GiB. 산정 근거는 `~/demo_gen/flux_lora/data/space.json`.
- **10:37 KST · BF16 LoRA 한 스텝 시험** — A5000 한 장에서 흰 머그 성공 시연의 연속 32개 행동으로 rank 32 어댑터를 1회 갱신했다. 학습 손실 0.226589, 최대 GPU 메모리 15,925.52MiB. 저장 후 새 프로세스에서 어댑터 642개 텐서의 해시 일치를 확인했다. 미사용 장면 점수는 별도 평가한다. 산출물 `~/demo_gen/flux_lora/checkpoints/step-000001/`.
- **지시문 목록 생성** — 팀 공식 210개 에피소드와 비공개 12과제에서 중복 제거 후 지시문 193개를 저장했다. 커밋 `b15dab7`.
- **이미지 빌드** — 1스텝 캐시 이미지 빌드 성공. 검증에 사용한 digest는 `sha256:0c4c745622f812a4542cfdf9224185427237b7768929a311bec0eb63d963c04f`다.
- **02:40 KST · 비공개 12과제 재현 시험 완료** — 실행 `434f2411cf300e4f`는 12/12 채점, 평균 부분 점수 34.72%, 완전 성공 2/12였다. 전체 12개 타이밍 파일의 239회 호출 중앙값 0.316초, 최대 0.852초, 15초 초과 0회. 시작 캐시 목록은 193개지만 수집된 정책 로그에서 실제 적재 개수는 확인되지 않았다. 합산 예약 해제 후 계정 차감 2.3272크레딧, 잔액 41.2588크레딧. 연구일지
- **10:22 KST · 캐시 전후 네 과제 대조** — 에피소드의 지시문을 대조해 동일 과제를 연결했다. 머그·녹색 물체·바나나 상자·그릇 선반에서 첫 왕복은 5,127~5,430ms에서 313~318ms로 줄었고, 각 과제의 후속 호출 중앙값은 318~319ms에서 315~318ms였다. 전체 12과제 최대 852ms, 15초 초과 0/239회. 1스텝의 12과제 평균 34.72%는 기존 분기 38.89%, π0.5 62.50%보다 낮았다. 측정 기록
- **조건 판정 · 기한 초과 또는 시작 실패 시** — 캐시 이미지의 비공개 12/12 및 공식 210/210회가 채점되어 이번 실행에는 실패 시 조치가 적용되지 않았다. 공식 결과
- **09:54 KST · FLUX 1스텝 캐시 이미지 공식 제출** — 과제별 점수 비교에 앞서 공식 평가 `competition.sim_stage_2_v5`에 접수했다. 제출 ID `7e7142d867c3664c`, digest `sha256:0c4c745622f812a4542cfdf9224185427237b7768929a311bec0eb63d963c04f`. 11:28 종료 확인, 210/210 채점, 종합 26.67%. 네 부문 결과
- **11:28 KST · 최고 이미지 복구 제출** — 공식 FLUX 종합 26.67%로 기존 최고 43.33%보다 낮아 기존 최고 `7779620e87e38fda`의 digest `sha256:b679f1d95038036bb4ac474d1c3ff677c55f12b3aaa2259938d13696f4dff53a`를 재접수했다. 복구 제출 ID `2792eb942c50c57c`, 접수 시 대기. 새 점수는 평가 종료 후 확인한다.

**미완료 및 이월 대상 · 1개**

- **FP8r 동시 부하 재현 · 호환 GPU 대기** — 지원 GPU 확보 후 공식 이미지로 요청별 대기·추론 시간을 측정한다. 로컬 A5000은 SM86이다. 비공개 단일 과제에서는 1스텝이 빨라졌지만 부분 점수가 0.5→0으로 낮아졌다. FLUX 검토 결과

## 2026-12-07 연구 마감

<!-- daily-close:2026-12-07 -->

[당일 액션플랜](superpowers/plans/2026-12-07-daily-actions.md)

**완료 기록 · 23개**

- **공식 기록에서 두 모델의 강점이 갈리는 과제를 찾았다.** 팀 최고의 MolmoSpaces 점수와 π0.5 단독의 RoboLab 점수를 회차 수대로 합산하면 π0.5의 첫 평가 기준 47.26%, 재평가 기준 49.54%다. 두 평가에서 공통으로 π0.5가 팀 최고를 앞선 RoboLab 과제는 표준 13개, lab 3개였다. ‘그릇을 회색 통에 넣기’와 ‘큐브 또는 바나나 중 하나를 그릇에 넣기’에서 팀 최고는 각각 0점, π0.5는 두 평가 모두 각각 1점이었다. 과제당 평가별 1회이고 초기 배치의 일치 여부는 알 수 없다. 47.26~49.54%는 별도 제출의 부문 점수를 조합한 값이며, 새 모델의 실측 점수는 로컬 비교에서 구한다. 팀 최고 공식 결과 · π0.5 공식 두 회차 비교
- **두 모델의 첫 비교를 마쳤다.** 팀 최고와 π0.5 단독은 그릇→회색 통(배치 713901)에서 **0 대 0**, 큐브 또는 바나나→그릇(713902)에서 **1 대 1**이었다. 그릇 과제에서는 둘 다 그릇을 잡고 투입에 실패했고, 선택 과제에서는 둘 다 바나나를 넣었다. 총 4회 모두 채점됐다. 모델 간 최초 물체 자세·관절·그리퍼 차이는 두 쌍 모두 0이었고, 렌더링된 첫 영상에는 작은 차이가 있었다. 과제당 한 배치에서 점수 이점이 없어 새 분기 두 개를 최종 후보에서 껐다.
- **노란 블록 후보를 제작하고 미사용 배치에서 팀 최고와 비교했다.** C2의 기존 정책과 바나나 먼저 분기를 유지하고, 노란 블록을 빨간 블록에 올리는 명시적 지시를 π0.5에 보낸다. 이전 후보가 서로 다른 두 배치에서 팀 최고 대비 0→1점을 얻고 겨자 성공을 유지했던 동작이다. 이번 후보는 사전 지정한 새 배치에서 쌓기 점수를 올리고 두 대조 과제의 성공을 유지했다. 이전 후보의 근거 · 이번 후보의 실측
- **4. NVIDIA Alpamayo 2 Edge의 영상 판별을 병렬 평가했다.** 세 배치에서 바나나의 그릇 투입 여부 5/6건, 처음 들어 올린 물체 3/6건을 맞혔다. 큐브를 먼저 든 3건은 모두 놓쳤다. A5000 최대 6,763MiB, 질문당 전처리·생성 중앙값 1.95초였다. 실험 기록
- **5. Alpamayo 로봇 행동 모델을 학습하고 미사용 배치에서 검증했다.** 바나나→큐브 시연 16회·8배치에서 한 행동과 네 연속 행동 출력층을 학습했다. 새 배치 918251·918252는 두 모델 모두 최종 0점이었다. 네 행동 모델은 918251에서 바나나를 잡아 8.34cm 들어 올렸고 투입에 실패했다. 같은 918251에서 C2 대조는 0.5점이었다. 직전 그리퍼 명령을 추가한 세 번째 출력층은 검증 그리퍼 오차가 커 연구용으로 보관했다. 행동 학습과 실제 조작 결과
- **6. Alpamayo 네 행동 모델 후속 학습과 조작 비교를 완료했다.** 학습용 시연에서 관측 489개를 추가해 총 777개로 14에폭 학습했다. 새 배치 8261057·8261058에서 양쪽 모델 모두 0점이었다. 후속 모델은 두 번째 배치에서 바나나를 6.93cm 들어 올렸으나 투입하지 못했고, 첫 번째에서는 접촉하지 못했다. 제출 후보 승격은 보류한다. 후속 학습 연구일지
- **C2 공식 제출.** 로컬 8개 장면에서 팀 최고와 7개 동점, 바나나→큐브에서 0.5점 앞섰다. 검증한 이미지와 레지스트리 이미지의 구성 ID가 일치하는지 확인하고 승인받은 C2를 한 번 접수했다. 제출 근거와 기록
- **비교 기준과 한도 확인.** 팀 최고 제출은 `7779620e87e38fda`(43.33%), 같은 이미지의 복구 제출은 `2792eb942c50c57c`(41.78%)였다. 09:11 기준 비공개 가용 크레딧은 36.2995, 예약은 0이었다. 공식 최고 성적 · 복구 성적
- **오늘 1차 공식 제출.** 오전 큐브 후보 `sha256:4940247b488ec5123bc51390e3e5c0fed4b35440b1a3e593c69199847a3dc301`을 접수했다.
- **큐브 후보 평가와 재제출 판정.** 로컬 16회·혼합 12세션을 마쳤다. 공식 종합이 팀 최고보다 10.20%p 낮아 같은 이미지의 재제출을 보류했다. 큐브 후보의 부문별 결과
- **Devin PR #6 평가.** 비공개 12과제 평균은 후보 30.56%, π0.5 단독 62.50%였다. 개선 0개·동률 7개·하락 5개로 공식 제출을 보류했다.
- **MolmoSpaces 97·345번 재현.** 12/12회를 채점했다. 팀 최고와 PR #6은 각각 4/4회, 노란 블록 2호는 3/4회 성공했다.
- **20위권 실험의 목표와 대조 선정.** 첫 목표는 바나나 먼저, 대조는 큐브 먼저·겨자로 고정했다. 후속 후보는 바나나 목적지 구분과 오렌지·라임 옮기기다. 공식 과제별 비교
- **10위권 학습용 실패 장면 선정.** 첫 물체를 잡지 못하거나, 잡은 물체를 운반한 뒤 용기에 넣지 못한 장면을 분류하고 대표 영상을 골랐다.
- **오전 바나나 후보 A 제출·지출 판정.** 새 배치 3개 중 목표가 개선된 배치는 1개였다. 최소 2개 개선 기준에 미달해 제출을 보류했다. 기존 비공개 12과제에 목표 지시가 없어 추가 크레딧을 쓰지 않았다. 이후 목표를 포함한 비공개 평가가 필요할 때만 기준·후보 2회, 합산 최대 6크레딧으로 제안한다.
- **오후 투입 교정 시연 수집.** 관절 명령을 기록한 5회 중 바나나 장면 12077은 0→0.5점이었다. 관절·그리퍼 명령 106개와 세 카메라 영상을 학습용으로 검증했다. 개선이 없었던 큐브·겨자 4회는 제외했다.
- **수정 후보 B의 제출 기준 검증.** 팀 최고 모델과 24회를 비교했다. 바나나 먼저는 새 배치 점수합 1→3, 독립 배치 0→1이었다. 큐브 먼저는 네 배치 모두 0점, 겨자는 모두 1점으로 양쪽이 같았다. A5000 24GB에서 혼합 12세션 36개 요청의 최대 응답은 6.25초, 오류·빈 행동·15초 초과는 각각 0건이었다. 시드별 점수와 제출 근거
- **오늘 2차 공식 제출.** 검증한 B 이미지 `sha256:9e89284f054f34039d6f721cb987a6a38fa44b3b6709ef0d7df3e1d1846cfdfd`를 승인 후 제출했다.
- **후보 B의 공식 종합·부문·과제별 성적 확인.** 바나나 먼저는 팀 최고 대비 0→1점, 큐브 먼저는 0→0점이었다. MolmoSpaces 표준은 21/50→4/50회 성공으로 줄어 팀 최고 대비 종합 13.33%p 하락했다. 부문별 표와 최종 분석
- **기존 바나나 후보 A와 수정 후보 B 직접 비교.** 15:31에 같은 세 배치의 추가 9회를 마쳤다. A→B 성공 횟수는 바나나 먼저 3→3, 큐브 먼저 0→0, 겨자 2→3이었다. 큐브 먼저·겨자의 추론 중앙값은 약 1.11→1.02초였고 바나나 먼저는 양쪽 모두 0.145초였다. 462개 요청 중 15초 초과는 0건이었다. 별도 고정 난수 측정 48쌍의 첫 명령은 일치했고, GPU·CPU 부하까지 일치한 쌍은 0개여서 지연 차이의 원인은 미확정이다.
- **기존 정책의 첫 행동과 응답시간 비교.** 15:40에 세 이미지의 동일 관측·난수 비교를 마쳤다. 27/27쌍에서 15스텝 행동이 모두 일치했다. 서랍 97번에서 팀 최고·기존 경로 대조·오전 큐브 후보의 첫 명령 도착은 시작 관측 후 각각 0.528·1.320·1.320초, 점수는 1·0·1이었다. 실제로 발행한 명령은 팀 최고와 나머지 두 이미지 간에는 16번째부터, 대조와 큐브 후보 간에는 31번째부터 갈렸다. 같은 지연에서도 결과가 갈려 첫 지연만으로 점수 차이를 설명할 수 없다. 포크 345번은 기존 기록을 재사용했다. 팀 서버 원자료는 `~/demo_gen/robolab_dec07/fallback-seeded-r21aCg/RESULT.md`다.
- **22:00 이후 · 개선 후보 이미지 준비.** 사용자 요청에 따라 남은 한도는 개선 후보용으로 두었다. 노란 블록 분기를 추가한 이미지를 빌드하고, 위 표의 점수와 24GB 동시 부하를 확인했다. 공식 접수는 후보별 별도 승인이 필요하다. 팀 제출 절차
- **서버 자원 확보.** A5000 두 장과 RAM·디스크 여유를 확인하고 정책 추론과 시뮬레이션에 배정했다. 15:31에 A·B 비교를 마치고 두 GPU를 반환했다.

**미완료 및 이월 대상 · 6개**

- **후속 학습 · 두 모델이 함께 실패한 동작의 교정 시연을 모은다.** 반복해서 실패한 단계 하나를 골라 실패 직전부터 재파지 또는 투입까지 수집한다. 12월 8~11일에는 같은 양의 성공 시연만 쓴 모델과 교정 시연을 섞은 모델을 새 장면에서 비교한다.
- **1. Droid Mini 집기·놓기 18장면을 재현한다.** 집기 9개와 집어서 놓기 9개에서 팀 최고는 15/18회, B는 2/18회 성공했다. 두 모델을 같은 초기 상태와 난수로 비교하고, 장면별 내부 정책·명령 도착 시각·접촉·파지·놓기·최종 점수를 기록한다. 숟가락 집기처럼 성공을 잃은 장면과 셰이커 집기처럼 성공을 유지한 장면을 먼저 대조해, 어느 단계에서 실패가 시작되는지 확인한다.
- **2. 팀 최고 모델을 바탕으로 새 후보 C를 만들고 통합 영향을 분리한다.** 같은 장면·입력에서 팀 최고 원본, π0.5를 탑재하고 호출을 끈 대조, 바나나 먼저 지시에만 π0.5를 호출하는 후보를 비교한다. 각 모델의 실제 GPU 상주 상태·기존 정책의 지연·최종 점수를 기록한다. 대조부터 집기 성적이 떨어지면 메모리 배치와 지연을 조사하고, 바나나 분기 활성 시에만 떨어지면 지시 분류와 세션 처리를 확인한다.
- **3. 미사용 배치의 네 부문 점수로 다음 제출을 판정한다.** 진단용 18장면과 분리한 배치를 미리 고정해 팀 최고와 C를 대조한다. MolmoSpaces 표준·lab에서 기존 성공을 확인하고, RoboLab에서는 바나나 순서·목적지, 오렌지·라임 옮기기, 장난감 통 넣기를 점검한다. 같은 배치에서 네 부문 점수를 공식 회차 비중 50·55·50·55로 가중해 팀 최고를 넘고 동일 이미지가 24GB·혼합 12세션을 통과하면 그 digest로 제출 승인을 요청한다. 측정하지 못한 부문은 미검증으로 기록한다.
- **전일 이월 · FLUX FP8r 동시 부하 재현.** 첫 응답에서 유효 행동이 0개였던 원인을 확인하고 호환 GPU를 확보하면, 공식 이미지 한 복제본에 1·4·12개 요청을 보내 대기·추론 시간을 측정한다. 현재 A5000은 SM86이다. 전일 마감 · FLUX 부하 측정 범위
- **12월 8~11일 · π0.5 교정 학습.** 8~9일에는 집·물체 배치별로 학습용과 독립 평가용 데이터를 나눈다. 10~11일에는 원본, 성공 시연만 학습한 모델, 성공·교정 시연을 함께 학습한 모델의 파지·투입 성공률과 최종 점수를 같은 미사용 배치에서 비교한다.

## 2026-12-08 연구 마감

<!-- daily-close:2026-12-08 -->

[당일 액션플랜](superpowers/plans/2026-12-08-daily-actions.md)

**완료 기록 · 11개**

- **전날 중단된 쌓기 실험의 로그 확인.** 정책 요청 17건은 모두 응답했고 720초 실행 제한에서 종료 점수가 누락됐다. 오늘 같은 배치에서 재실행해 종료 점수를 확보했다. 최초 중단 원인은 미확정이다. 실험 로그와 재실행 결과
- **교정 데이터 검산.** 4개 배치의 개입 7회 중 첫 바나나 투입은 3회 성공했다. 중복 제거 후 영상과 실제 관절 명령이 모두 있는 성공 자료는 12077 배치의 명령 106개다. 데이터 검산
- **노란 블록 후보를 팀 최고와 비교.** 쌓기 두 배치 모두 팀 최고 0점·후보 1점이었다. 겨자 두 배치와 주전자 한 장면에서는 양쪽 모두 1점이었다. 같은 이미지·배치 713914에서 노란 블록 분기만 껐을 때 0점, 켰을 때 1점이었다. 다섯 쌍의 비교표
- **Alpamayo 후속 학습과 조작 평가.** 바나나 투입 구간의 관측 99개를 더해 총 876개로 행동 출력층을 14에폭 학습했다. 새 배치에서 기존·후속 모델 모두 투입 0/2여서 체크포인트를 연구용으로 보존했다. 학습·재현·평가 결과
- **첫 공식 제출.** 11:00 보류 후 사용자 승인을 받아 11:06에 C2 노란 블록 후보를 접수했다. 제출 이미지와 로컬 검증 이미지가 일치했다. A5000 24GB 혼합 12세션에서 36/36건 유효, 최장 응답은 13.04초였다. 제출 영수증과 이미지 식별자
- **RoboLab 투입 3과제에서 팀 최고와 π0.5의 로컬 12회 비교를 완료했다.** 같은 물리 초기 상태의 6쌍에서 π0.5가 3회 앞섰고 3회 동점이었다. 큐브·블록 두 번째 배치는 팀 최고 0.5점·π0.5 1점, 큐브 또는 바나나 두 번째 배치는 팀 최고 0점·π0.5 1점이었다. 추가 미사용 배치에서 이득이 반복되는지는 위 후보 검증 항목에서 평가한다. 여섯 배치의 점수
- **실패한 두 배치에서 C2와 비교했다.** 11:28에 완료했다. 배치 382591667·144031582에서 C2의 바나나 우선 π0.5는 바나나와 큐브를 차례로 넣어 2/2회 완주했고, 기존·후속 알파마요는 각각 0/2였다. 첫 배치의 후속 모델은 바나나에서 약 20cm 떨어졌을 때 닫기 명령을 냈고, 두 번째는 잠깐 접촉해 0.93mm 들어 올렸다. 배치별 점수와 파지 분석
- **새 학습 배치 두 곳에서 교정 시연을 수집했다.** 185309129에서는 알파마요가 빈손으로 닫았고, 185309497에서는 접근이 빗나갔다. 두 곳 모두 전문가 개입 후 바나나 투입 0→0.5점이었으며, 영상·관절·그리퍼 명령을 대조했다. 예비 배치 185309823에서는 실제 파지 상실 뒤 전문가가 재파지해 투입했다. 이 세 번째 시연의 명령 197개는 다음 학습용으로 보존했다. 세 시연의 투입은 모두 전문가 개입 후 성공했다. 교정 시연과 비교 조건
- **교정 시연의 효과를 세 독립 배치에서 평가했다.** 11:54에 3개 모델 × 3개 배치 평가를 마쳤다. 기존·일반 시연 추가·교정 시연 추가 모델의 바나나 투입은 모두 0/3이었다. 일반 모델만 한 배치에서 7.80cm 들어 운반했다. 교정 모델은 연구용으로 보존한다. 학습 조건 및 단계별 성적
- **첫 제출의 공식 결과를 연구일지에 기록.** 노란 블록 쌓기는 기존 C2의 0점에서 1점으로 올랐다. 나머지 209회에서 합계 2⅓점이 줄어 네 부문 가중 종합은 41.86%였다. 부문별 성적과 과제별 비교
- **투입 3과제 개선 후보 공식 제출.** 독립 배치에서 목표 과제 0/3점→3/3점, 겨자·주전자 2/2점 유지, 12세션 부하 통과를 확인했다. 사용자 승인 후 17:25에 공식 접수했다. 두 lab 부문은 공식 채점에서 확인한다. 복구 이미지 검토는 22:00 예정이며 별도 승인이 필요하다. 제출 영수증과 근거

**미완료 및 이월 대상 · 10개**

- **Droid Mini 18장면의 공식 감점 원인 확인.** 공식 집기 9개·집어서 놓기 9개에서 팀 최고는 15/18, 후보 B는 2/18이었다. 오늘 셰이커 #173과 국자 #592에서 팀 최고·B는 각 장면 모두 1점이었다. #592의 공식 B 0점은 로컬에서 재현되지 않았다. 국자 장면 실측 별도로 병 놓기 #280의 보존 로그에서는 팀 최고·C2가 각각 1점이었지만 공식 C2는 0점이었다. 남은 장면은 공식 카메라 순서·시간 조건에서 두 모델을 순차 실행해 첫 명령, 접촉, 파지, 방출, 종료 점수를 비교한다.
- **교정 시연 수집.** 바나나 12078은 성공 구간의 영상과 실제 관절·그리퍼 명령을 다시 수집한다. 그릇→회색 통은 새 학습 배치에서 파지 직후 전문가에게 제어를 넘겨 운반·방출·통 안착을 기록한다. 성공과 실패를 나눠 보존하고 713901은 평가 전용으로 유지한다. 알파마요는 들어서 운반한 배치에서 방출·안착을, 그 전에 실패한 배치에서 파지 유지를 점검한다.
- **C 계열의 π0.5 통합 영향 분리.** 같은 입력·배치에서 팀 최고 원본, π0.5를 메모리에 올리고 호출을 끈 모델, 바나나 먼저 지시에서만 호출을 켠 모델의 가중치 상주 상태·응답 지연·기존 과제 점수를 비교한다. 새 분기를 적용할 때도 원본·적재 후 호출 끔·목표 지시에서 호출 켬을 같은 조건으로 대조한다. 기존 성공 과제인 서랍 닫기·겨자 투입·Droid Mini 집기를 함께 확인하고, 목표 과제의 이득과 기존 과제의 손실을 따로 합산한다.
- **12월 8~11일 π0.5 교정 학습.** 8~9일에 일반 성공·개입 후 회복·미회복 시연을 나누고 동일 배치의 반복은 한 묶음으로 둔다. 10~11일에는 원본, 성공 시연만 사용한 모델, 같은 양의 성공·교정 시연을 섞은 모델을 학습에 쓰지 않은 배치에서 비교한다. 파지·운반·방출 및 최종 성공을 기록한다.
- **팀 최고 이미지(43.33%)에서 개선 후보를 만들고 순이득을 검증한다.** 기존 C2의 노란 블록 한 회만 성공으로 바뀌면 종합은 42.97%다. 실제 노란 블록 후보는 팀 최고 대비 RoboLab 표준 +3.92점, MolmoSpaces 표준 −1점·lab −4점, RoboLab lab −2점으로 총 3.08점 낮았다(210점 만점). 아래 12회 비교와 추가 미사용 배치에서 이득이 반복된 과제에만 π0.5를 적용한다. 후보와 팀 최고를 같은 배치에서 실행해 새로 얻은 점수와 기존 성공에서 잃은 점수를 부문별로 기록한다. 특히 두 lab의 서랍 닫기·물체 옮기기를 대조하고, 22시 제출 판단에 측정한 순이득과 아직 확인하지 못한 부문을 함께 제시한다. 공식 과제별 손익
- **MolmoSpaces 어려운 집기·놓기에서 두 정책을 직접 비교한다.** 학습·기존 검증에 쓰지 않은 집에서 집기 12장면, 놓기 12장면을 고정한다. 초기화에 성공한 집기 4장면·놓기 5장면부터 GPU가 비면 비교하고, 나머지 15장면은 필요한 배경 파일을 확보해 초기화한다. 각 장면에서 팀 최고가 선택한 정책과 나머지 정책(MolmoAct2 또는 MolmoBot)에 같은 지시·배치·카메라를 준다. 기존 실패를 회복한 수, 기존 성공을 잃은 수, 접촉→들기→운반→방출 중 첫 실패를 기록한다. 반복되는 실패 단계부터 교정 시연을 수집한다.
- **월드모델이 더 나은 투입 동작을 고를 수 있는지 평가한다.** 위 RoboLab 비교에서 확보한 관측·후보 행동과 실제 투입 결과를 짝지어 보존한다. 별도 미사용 배치에서 결과를 가린 채 두 후보 중 하나를 고르게 하고, 선택 정책을 로컬 시뮬레이터에서 실행해 팀 최고 고정·π0.5 고정 대비 최종 투입률과 추가 추론 시간을 비교한다. 오늘은 비교용 기록을 먼저 확보한다.
- **독립 배치에서 네 부문 로컬 비교.** 기존 C2의 표준 6장면은 팀 최고→C2가 MolmoSpaces 2/2→2/2점, RoboLab 0/4→0.5/4점이었다. 새 후보의 네 부문 비교에는 MolmoSpaces lab 55회용 `droid-sim-v0` 장면 팩과 RoboLab lab 55개 과제 클래스가 필요하다. 08:21 로컬 확인 시 장면 팩이 없었고 lab 클래스는 0/55개였다. 에셋을 확보하면 초기화와 채점을 확인하고 독립 배치 결과를 공식 회차 비중(50·55·50·55)으로 비교한다.
- **FLUX FP8r 동시 부하 실측.** 로컬 A5000(SM86)에서 실행할 수 없어 호환 GPU 확보를 기다린다. 확보 후 동일 이미지 한 복제본에 동시 요청 1·4·12개를 보내 첫 유효 행동 수와 대기·추론 시간을 기록한다. 기존 크레딧 실험과 장비 조건
- **서버 자원 확보와 인계.** 다음 실행에 필요한 GPU·RAM·디스크를 확인하고 사용을 마친 자원을 반환한다. FLUX 호환 GPU 확보 여부도 기록한다.

## 2026-12-09 연구 마감

<!-- daily-close:2026-12-09 -->

[당일 액션플랜](superpowers/plans/2026-12-09-daily-actions.md)

**완료 기록 · 0개**


**미완료 및 이월 대상 · 10개**

- **Droid Mini 18장면의 공식 감점 원인 확인.** 공식 집기 9개·집어서 놓기 9개에서 팀 최고는 15/18, 후보 B는 2/18이었다. 오늘 셰이커 #173과 국자 #592에서 팀 최고·B는 각 장면 모두 1점이었다. #592의 공식 B 0점은 로컬에서 재현되지 않았다. 국자 장면 실측 별도로 병 놓기 #280의 보존 로그에서는 팀 최고·C2가 각각 1점이었지만 공식 C2는 0점이었다. 남은 장면은 공식 카메라 순서·시간 조건에서 두 모델을 순차 실행해 첫 명령, 접촉, 파지, 방출, 종료 점수를 비교한다.
- **교정 시연 수집.** 바나나 12078은 성공 구간의 영상과 실제 관절·그리퍼 명령을 다시 수집한다. 그릇→회색 통은 새 학습 배치에서 파지 직후 전문가에게 제어를 넘겨 운반·방출·통 안착을 기록한다. 성공과 실패를 나눠 보존하고 713901은 평가 전용으로 유지한다. 알파마요는 들어서 운반한 배치에서 방출·안착을, 그 전에 실패한 배치에서 파지 유지를 점검한다.
- **C 계열의 π0.5 통합 영향 분리.** 같은 입력·배치에서 팀 최고 원본, π0.5를 메모리에 올리고 호출을 끈 모델, 바나나 먼저 지시에서만 호출을 켠 모델의 가중치 상주 상태·응답 지연·기존 과제 점수를 비교한다. 새 분기를 적용할 때도 원본·적재 후 호출 끔·목표 지시에서 호출 켬을 같은 조건으로 대조한다. 기존 성공 과제인 서랍 닫기·겨자 투입·Droid Mini 집기를 함께 확인하고, 목표 과제의 이득과 기존 과제의 손실을 따로 합산한다.
- **12월 8~11일 π0.5 교정 학습.** 8~9일에 일반 성공·개입 후 회복·미회복 시연을 나누고 동일 배치의 반복은 한 묶음으로 둔다. 10~11일에는 원본, 성공 시연만 사용한 모델, 같은 양의 성공·교정 시연을 섞은 모델을 학습에 쓰지 않은 배치에서 비교한다. 파지·운반·방출 및 최종 성공을 기록한다.
- **팀 최고 이미지(43.33%)에서 개선 후보를 만들고 순이득을 검증한다.** 기존 C2의 노란 블록 한 회만 성공으로 바뀌면 종합은 42.97%다. 실제 노란 블록 후보는 팀 최고 대비 RoboLab 표준 +3.92점, MolmoSpaces 표준 −1점·lab −4점, RoboLab lab −2점으로 총 3.08점 낮았다(210점 만점). 아래 12회 비교와 추가 미사용 배치에서 이득이 반복된 과제에만 π0.5를 적용한다. 후보와 팀 최고를 같은 배치에서 실행해 새로 얻은 점수와 기존 성공에서 잃은 점수를 부문별로 기록한다. 특히 두 lab의 서랍 닫기·물체 옮기기를 대조하고, 22시 제출 판단에 측정한 순이득과 아직 확인하지 못한 부문을 함께 제시한다. 공식 과제별 손익
- **MolmoSpaces 어려운 집기·놓기에서 두 정책을 직접 비교한다.** 학습·기존 검증에 쓰지 않은 집에서 집기 12장면, 놓기 12장면을 고정한다. 초기화에 성공한 집기 4장면·놓기 5장면부터 GPU가 비면 비교하고, 나머지 15장면은 필요한 배경 파일을 확보해 초기화한다. 각 장면에서 팀 최고가 선택한 정책과 나머지 정책(MolmoAct2 또는 MolmoBot)에 같은 지시·배치·카메라를 준다. 기존 실패를 회복한 수, 기존 성공을 잃은 수, 접촉→들기→운반→방출 중 첫 실패를 기록한다. 반복되는 실패 단계부터 교정 시연을 수집한다.
- **월드모델이 더 나은 투입 동작을 고를 수 있는지 평가한다.** 위 RoboLab 비교에서 확보한 관측·후보 행동과 실제 투입 결과를 짝지어 보존한다. 별도 미사용 배치에서 결과를 가린 채 두 후보 중 하나를 고르게 하고, 선택 정책을 로컬 시뮬레이터에서 실행해 팀 최고 고정·π0.5 고정 대비 최종 투입률과 추가 추론 시간을 비교한다. 오늘은 비교용 기록을 먼저 확보한다.
- **독립 배치에서 네 부문 로컬 비교.** 기존 C2의 표준 6장면은 팀 최고→C2가 MolmoSpaces 2/2→2/2점, RoboLab 0/4→0.5/4점이었다. 새 후보의 네 부문 비교에는 MolmoSpaces lab 55회용 `droid-sim-v0` 장면 팩과 RoboLab lab 55개 과제 클래스가 필요하다. 08:21 로컬 확인 시 장면 팩이 없었고 lab 클래스는 0/55개였다. 에셋을 확보하면 초기화와 채점을 확인하고 독립 배치 결과를 공식 회차 비중(50·55·50·55)으로 비교한다.
- **FLUX FP8r 동시 부하 실측.** 로컬 A5000(SM86)에서 실행할 수 없어 호환 GPU 확보를 기다린다. 확보 후 동일 이미지 한 복제본에 동시 요청 1·4·12개를 보내 첫 유효 행동 수와 대기·추론 시간을 기록한다. 기존 크레딧 실험과 장비 조건
- **서버 자원 확보와 인계.** 다음 실행에 필요한 GPU·RAM·디스크를 확인하고 사용을 마친 자원을 반환한다. FLUX 호환 GPU 확보 여부도 기록한다.

## 2026-12-10 연구 마감

<!-- daily-close:2026-12-10 -->

[당일 액션플랜](superpowers/plans/2026-12-10-daily-actions.md)

**완료 기록 · 0개**


**미완료 및 이월 대상 · 10개**

- **Droid Mini 18장면의 공식 감점 원인 확인.** 공식 집기 9개·집어서 놓기 9개에서 팀 최고는 15/18, 후보 B는 2/18이었다. 오늘 셰이커 #173과 국자 #592에서 팀 최고·B는 각 장면 모두 1점이었다. #592의 공식 B 0점은 로컬에서 재현되지 않았다. 국자 장면 실측 별도로 병 놓기 #280의 보존 로그에서는 팀 최고·C2가 각각 1점이었지만 공식 C2는 0점이었다. 남은 장면은 공식 카메라 순서·시간 조건에서 두 모델을 순차 실행해 첫 명령, 접촉, 파지, 방출, 종료 점수를 비교한다.
- **교정 시연 수집.** 바나나 12078은 성공 구간의 영상과 실제 관절·그리퍼 명령을 다시 수집한다. 그릇→회색 통은 새 학습 배치에서 파지 직후 전문가에게 제어를 넘겨 운반·방출·통 안착을 기록한다. 성공과 실패를 나눠 보존하고 713901은 평가 전용으로 유지한다. 알파마요는 들어서 운반한 배치에서 방출·안착을, 그 전에 실패한 배치에서 파지 유지를 점검한다.
- **C 계열의 π0.5 통합 영향 분리.** 같은 입력·배치에서 팀 최고 원본, π0.5를 메모리에 올리고 호출을 끈 모델, 바나나 먼저 지시에서만 호출을 켠 모델의 가중치 상주 상태·응답 지연·기존 과제 점수를 비교한다. 새 분기를 적용할 때도 원본·적재 후 호출 끔·목표 지시에서 호출 켬을 같은 조건으로 대조한다. 기존 성공 과제인 서랍 닫기·겨자 투입·Droid Mini 집기를 함께 확인하고, 목표 과제의 이득과 기존 과제의 손실을 따로 합산한다.
- **12월 8~11일 π0.5 교정 학습.** 8~9일에 일반 성공·개입 후 회복·미회복 시연을 나누고 동일 배치의 반복은 한 묶음으로 둔다. 10~11일에는 원본, 성공 시연만 사용한 모델, 같은 양의 성공·교정 시연을 섞은 모델을 학습에 쓰지 않은 배치에서 비교한다. 파지·운반·방출 및 최종 성공을 기록한다.
- **팀 최고 이미지(43.33%)에서 개선 후보를 만들고 순이득을 검증한다.** 기존 C2의 노란 블록 한 회만 성공으로 바뀌면 종합은 42.97%다. 실제 노란 블록 후보는 팀 최고 대비 RoboLab 표준 +3.92점, MolmoSpaces 표준 −1점·lab −4점, RoboLab lab −2점으로 총 3.08점 낮았다(210점 만점). 아래 12회 비교와 추가 미사용 배치에서 이득이 반복된 과제에만 π0.5를 적용한다. 후보와 팀 최고를 같은 배치에서 실행해 새로 얻은 점수와 기존 성공에서 잃은 점수를 부문별로 기록한다. 특히 두 lab의 서랍 닫기·물체 옮기기를 대조하고, 22시 제출 판단에 측정한 순이득과 아직 확인하지 못한 부문을 함께 제시한다. 공식 과제별 손익
- **MolmoSpaces 어려운 집기·놓기에서 두 정책을 직접 비교한다.** 학습·기존 검증에 쓰지 않은 집에서 집기 12장면, 놓기 12장면을 고정한다. 초기화에 성공한 집기 4장면·놓기 5장면부터 GPU가 비면 비교하고, 나머지 15장면은 필요한 배경 파일을 확보해 초기화한다. 각 장면에서 팀 최고가 선택한 정책과 나머지 정책(MolmoAct2 또는 MolmoBot)에 같은 지시·배치·카메라를 준다. 기존 실패를 회복한 수, 기존 성공을 잃은 수, 접촉→들기→운반→방출 중 첫 실패를 기록한다. 반복되는 실패 단계부터 교정 시연을 수집한다.
- **월드모델이 더 나은 투입 동작을 고를 수 있는지 평가한다.** 위 RoboLab 비교에서 확보한 관측·후보 행동과 실제 투입 결과를 짝지어 보존한다. 별도 미사용 배치에서 결과를 가린 채 두 후보 중 하나를 고르게 하고, 선택 정책을 로컬 시뮬레이터에서 실행해 팀 최고 고정·π0.5 고정 대비 최종 투입률과 추가 추론 시간을 비교한다. 오늘은 비교용 기록을 먼저 확보한다.
- **독립 배치에서 네 부문 로컬 비교.** 기존 C2의 표준 6장면은 팀 최고→C2가 MolmoSpaces 2/2→2/2점, RoboLab 0/4→0.5/4점이었다. 새 후보의 네 부문 비교에는 MolmoSpaces lab 55회용 `droid-sim-v0` 장면 팩과 RoboLab lab 55개 과제 클래스가 필요하다. 08:21 로컬 확인 시 장면 팩이 없었고 lab 클래스는 0/55개였다. 에셋을 확보하면 초기화와 채점을 확인하고 독립 배치 결과를 공식 회차 비중(50·55·50·55)으로 비교한다.
- **FLUX FP8r 동시 부하 실측.** 로컬 A5000(SM86)에서 실행할 수 없어 호환 GPU 확보를 기다린다. 확보 후 동일 이미지 한 복제본에 동시 요청 1·4·12개를 보내 첫 유효 행동 수와 대기·추론 시간을 기록한다. 기존 크레딧 실험과 장비 조건
- **서버 자원 확보와 인계.** 다음 실행에 필요한 GPU·RAM·디스크를 확인하고 사용을 마친 자원을 반환한다. FLUX 호환 GPU 확보 여부도 기록한다.

---

## 기록 양식

```markdown
## YYYY-MM-DD (요일): 한 줄 요약

**한 일**
-

**결과** (실험이면 설정과 점수: 모델/체크포인트, 데이터 수, 학습 스텝, chunk 길이, 로컬 strict 점수, 추론 지연 p50/p99)
-

**제출** (있을 때: transaction key, digest, submission id, 상태, 보드 점수, 남은 제출 계획)
-

**결정 / 이유**
-

**문제와 해결**
-

**다음 할 일**
-
```

## 2026-12-06 23:00 KST 마감

PR #6은 공식 RoboLab 표본 6/6개에서 목표 분기를 선택하지 못했고, MolmoSpaces 기존 성공 장면은 기준 5/5에서 후보 3/5로 줄었다. 12세션 최대 지연은 혼합 6.423초, MolmoSpaces 지정 10.166초였으며 오류와 15초 초과는 없었다. 공식 제출을 보류했다. 공식 3회 중 남은 1회는 보존했다. 통합 이미지 점수 비교, 큐브·바나나 분기, MolmoSpaces 실패 2건 재현, FP8r 진단 및 12요청 측정을 이월했다. [다음 날 플랜](superpowers/plans/2026-12-07-daily-actions.md)

## 2026-12-07 · 팀 크레딧 사용 내역

12월 5~6일 Positronic 비공개 평가에서 **13.7005크레딧**을 사용했다. 12월 7일 09:11 KST 계정 조회 기준 가용 잔액은 **36.2995**, 예약액은 **0**이다. 시작 잔액 50.0000과의 차이가 누적 차감액과 일치한다.

| 비공개 평가 | 실제 차감(크레딧) | 확인한 결과 |
|---|---:|---|
| 기존 분기와 π0.5 단독, RoboLab 12과제씩 | 4.3942 | 평균 부분 점수 38.89%와 62.50%. 큐브·바나나는 기존 분기 0점, π0.5 1점이었다. [과제별 비교](robolab-subset12-2026-12-05.md) |
| FLUX FP8r 최초 12과제 | 0.0000 | 응답 기한 초과로 채점 0/12. 예약한 2.9218크레딧은 전액 해제됐다. [평가 기록](flux-robolab-subset12-2026-12-05.md) |
| FLUX 4스텝·1스텝, 녹색 물체 집기 | 0.2330 | 1스텝에서 첫 호출 이후 지연 중앙값은 1.159초에서 0.323초로 줄고 부분 점수는 0.5에서 0으로 하락했다. [지연·점수 비교](flux-latency-review-2026-12-05.md) |
| FLUX 4스텝·1스텝, 동일 4과제 | 1.7868 | 평균 부분 점수는 각각 12.5%, 37.5%. 기록된 141회 호출 모두 15초 이내였다. |
| 캐시를 적용한 FLUX 1스텝, 12과제 | 2.3272 | 12/12회 채점, 평균 부분 점수 34.72%, 완전 성공 2/12. 최대 응답 시간은 0.852초였다. |
| 노란 블록 2호, 12과제 | 2.2157 | 평균 40.28%, 완전 성공 3/12. 노란 블록은 개선됐지만 큐브 통 정리와 작은 버터에서 하락해 공식 제출을 보류했다. [과제별 결과](yellow-route-2026-12-06.md) |
| FLUX 세션 상한 1·4·12 비교 | 0.3580 | 36/36회 채점, 202회 호출 모두 15초 이내. 상한 12 설정에서 관측한 최대 동시 호출은 3건이었다. [서버 부하 측정](flux-private-session-limits-2026-12-06.md) |
| FLUX 단일 서버 동시 요청 진단 2회 | 0.0213 | 첫 실행은 내부 계측 행을 회수하지 못했고 후속 실행은 첫 응답의 유효 행동이 0개였다. 동시 요청 12건의 지연은 미측정이다. |
| PR #6 통합 후보, 12과제 | 2.3643 | 목표 π0.5 경로 선택은 1/12회. 평균 30.56%로 π0.5 단독 62.50%보다 낮아 공식 승격을 보류했다. [검증 기록](superpowers/plans/2026-12-07-daily-actions.md) |
| **합계** | **13.7005** | **50.0000 − 36.2995** |

차감액은 소수점 넷째 자리까지 표시했다. 실행별 청구액이 없는 실험은 정산 전후 계정 잔액 차이로 산정했다. FLUX 단일 서버 진단 2회와 PR #6은 팀 서버의 `~/demo_gen/robolab_dec06/` 아래 `flux-loopback/`, `flux-loopback-metadata/`, `pr6-validation/private12/`에 보관한 계정 스냅샷의 확정 잔액(`posted_units`)을 대조했다.

12월 7일 큐브·바나나 후보 제출은 공식 제출 기회 1회를 사용했다. 로컬 후보 비교 16회, A5000 혼합 12세션 검증, MolmoSpaces 재현 12회의 추가 플랫폼 차감은 0이었다. Alpamayo 2 Edge는 연구 계획 단계로 지출이 없었다.

### 크레딧 실험에서 얻은 인사이트와 다음 후보 판단

- **실제 입력에서 선택된 모델을 확인한다.** 비공개 RoboLab 12과제에서 π0.5 단독의 평균 부분 점수는 62.50%였지만 PR #6은 30.56%였다. 12세션 모두 식별자가 비었고 π0.5 호출은 1회였다. 다음 후보는 빈 식별자를 포함한 실제 관측을 재생하고 지시별 선택 경로를 로그에서 확인한다. [PR #6 비교](superpowers/plans/2026-12-07-daily-actions.md)
- **FLUX는 지시별로 속도와 성공률을 함께 평가한다.** 녹색 물체 집기에서 1스텝은 첫 호출 이후 지연 중앙값을 1.159초에서 0.323초로 줄였지만 부분 점수는 0.5에서 0으로 떨어졌다. 캐시 적용 후 12과제를 모두 채점했어도 평균은 34.72%였다. 기존 정책이 실패하고 FLUX가 성공한 지시부터 새 배치에서 비교한다. 공식 시간 초과 원인과 FP8r 단일 서버의 12요청 동시 지연은 여전히 미확인이다. [지연 비교](flux-latency-review-2026-12-05.md) · [동시 요청 실측 범위](flux-private-session-limits-2026-12-06.md)
- **목표 과제에서 얻은 성공과 대조 과제에서 잃은 성공을 함께 센다.** 노란 블록 2호는 목표 점수가 0→1로 올랐지만 큐브 통 정리는 ⅔→0, 작은 버터는 1→0이었고 완전 성공은 기준과 같은 3/12였다. 12월 7일 별도 로컬 비교에서도 큐브 후보는 순서 없는 지시에서 1회 더 성공하고 ‘바나나 먼저’에서 1회 덜 성공해 기준·후보 모두 3/8이었다. 다음 비공개 평가에는 같은 초기 상태의 반복 비교에서 순이득이 관찰된 후보를 우선한다. [노란 블록 2호 결과](yellow-route-2026-12-06.md) · [큐브 후보 시드별 결과](superpowers/plans/2026-12-07-daily-actions.md)

**12월 7일 09:24 KST 공식 평가 중간 결과.** 제출 `1d5347a05d8551a4`는 MolmoSpaces 표준 34.00%(50/50회 채점), lab 38.18%(55/55회 채점)로 두 부문을 마쳤다. RoboLab 표준과 lab은 실행 중으로 조회됐으며 채점은 각각 0/50회, 0/55회였다. 종합 점수는 미확정이다.

## 2026-12-07 · 큐브·바나나 후보 공식 최종 결과

공식 제출 `1d5347a05d8551a4`는 **210/210회 채점, 종합 33.13%**로 종료됐다. 제출 이미지는 `sha256:4940247b488ec5123bc51390e3e5c0fed4b35440b1a3e593c69199847a3dc301`이다. 네 부문 모두 직전 제출보다 낮았다. [공식 평가](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=1d5347a05d8551a4)

| 부문 | 채점 | 큐브 후보 | 직전 제출 | 기존 최고 제출 |
|---|---:|---:|---:|---:|
| MolmoSpaces 표준 | 50/50 | 34.00% | 40.00% | 42.00% |
| MolmoSpaces lab | 55/55 | 38.18% | 54.55% | 60.00% |
| RoboLab 표준 | 50/50 | 21.17% | 29.49% | 23.99% |
| RoboLab lab | 55/55 | 38.18% | 41.82% | 45.45% |
| **에피소드 수 가중 종합** | **210/210** | **33.13%** | **41.78%** | **43.33%** |

**목표 분기는 공식 실행에서 관측되지 않았다.** 후보가 π0.5를 선택하도록 설정한 ‘순서 없이 큐브와 바나나를 모두 그릇에 넣기’(`RubiksCubeAndBananaTask`)는 이번 RoboLab 표준 50개·lab 55개 과제별 결과에 없었다. 네 부문의 정책 로그에서도 기록된 경로는 모두 `hybrid`였고 `route=pi05`는 0건이었다. 따라서 이번 공식 점수로 목표 지시에서 π0.5의 효과를 측정할 수 없다. 전체 하락의 원인도 이 분기 하나로 특정할 수 없다.

**점수 하락의 범위.** 직전 제출과 같은 이름의 과제별 부분 점수를 대조하면 RoboLab 표준은 개선 3·동률 38·하락 9개, lab은 개선 4·동률 45·하락 6개였다. 표준의 ‘바나나 먼저, 큐브 다음’은 직전 1점에서 0점으로 내려갔고 ‘큐브 먼저, 바나나 다음’은 두 제출 모두 0점이었다. MolmoSpaces에서도 직전보다 표준 성공이 3회, lab 성공이 9회 줄었다. 과제별 1회 표본이므로 원인 판별에는 같은 초기 상태에서의 반복 비교가 필요하다.

**다음 후보 판단.** 같은 이미지는 재제출 보류. 다음 분기 후보는 공식 과제 목록 및 리플레이의 지시 문구와 대조해 적용 범위를 먼저 확인한다. 목표·대조 지시의 실제 선택 경로를 기록한 뒤, 여러 초기 배치에서 얻은 성공과 잃은 성공을 함께 비교한다. 공식 결과·정책 로그 원본은 팀 서버의 `~/demo_gen/robolab_dec07/cube-official/`에 보관했다. [로컬 비교와 부하 검증](superpowers/plans/2026-12-07-daily-actions.md) · [직전 제출](stage2-2792eb942c50c57c.md)

### 12월 7일 바나나 우선 후보 검증

바나나를 먼저 넣는 공식 지시만 π0.5에 보내고 나머지는 기존 정책이 처리하도록 한 후보를 로컬에서 검증했다. 공식 최고 분기, π0.5, FLUX, 12월 7일 큐브 후보의 RoboLab 표준 50과제와 lab 55과제를 제출별로 대조했다. 아래 지시는 네 제출 모두 표준에서 각 1회, lab에서 각 0회였다. 점수는 각 제출의 단일 배치 부분 점수다.

| 공식 지시 | 최고 분기 | π0.5 | FLUX | 큐브 후보 |
|---|---:|---:|---:|---:|
| 바나나 먼저, 큐브 다음 | 0 | 1 | 0 | 0 |
| 큐브 먼저, 바나나 다음 | 0 | 0 | 1 | 0 |
| 바나나를 베이글 접시로 | 0 | 0 | 1 | 0.5 |
| 바나나를 일반 접시로 | 1 | 1 | 0 | 0 |
| 오렌지 또는 라임을 나무 그릇으로 | 0 | 0 | 1 | 0 |

기존 비공개 12과제 구성에는 위 지시가 모두 빠져 있다. 바나나와 큐브를 순서 없이 넣는 별도 지시는 포함됐다. 같은 12과제를 다시 결제해도 이번 분기의 목표 성능을 측정할 수 없어 추가 지출은 보류했다. 동일한 공식 과제 구성이 반복되고 다른 점수가 모두 유지될 때 바나나 먼저 1건에서 가능한 종합 이득은 최대 약 0.48%p(1/210)다. 팀 서버의 원문과 제출별 근거는 `~/demo_gen/robolab_dec07/official-instruction-coverage-2026-12-07.md`에 있다.

로컬 기준은 공식 최고 이미지(레지스트리 digest 앞 12자리 `b679f1d95038`), 실험 후보는 로컬 이미지 ID 앞 12자리 `3a321ffc318a`다. 시드 12073~12075에서 바나나 먼저 점수합이 1.0→2.5, 큐브 먼저 0→0, 겨자 3→2였다. 시드 12073의 겨자 단독 재실행에서는 기준 0·후보 1로 첫 결과(기준 1·후보 0)가 뒤집혔다. 같은 배치에서 두 모델 모두 두 번 중 한 번 성공했다. 원본 18회와 진단 반복 2회를 구분해 보관했다.

주실험에서 기준의 미완료 5회는 첫 물체를 잡지 못한 경우였다. 후보의 미완료 5회는 모두 잡은 물체를 목표 용기에 넣지 못한 경우였다. 큐브 먼저 지시에서 두 모델 모두 세 번 연속 0점이었으나, 후보는 세 번 모두 첫 큐브를 잡았다. 이 두 동작군을 교정 시연의 우선 대상으로 삼는다. [오늘 액션플랜](superpowers/plans/2026-12-07-daily-actions.md)

기존 PR #6의 MolmoSpaces 실패도 12월 7일 성공 리플레이와 비교했다. 서랍 닫기 97번과 포크 집기 345번의 첫 시뮬레이터 상태 차이는 모두 0이었으나 첫 관절 명령부터 달랐다. 97번은 과거 실패에서 서랍 최소 개방값이 0.119였고 두 재현 성공은 0.039와 0.006이었다. 345번은 실패 때 최고 들기 높이가 0.73cm, 성공 때 9.94cm와 11.53cm였다. 같은 초기 배치에서도 실행 간 편차가 있어 작은 첫 명령 차이를 실패 원인으로 특정할 수 없다. 비교 원자료는 팀 서버의 `~/demo_gen/robolab_dec07/molmo-repeat/pr6-replay-comparison.csv`에 있다.

큐브 먼저·겨자 대조의 실제 추론 왕복시간 중앙값은 기준 0.322~0.323초, 후보 1.108~1.110초였다. 큐브 먼저 세 배치의 총 시뮬레이션 시간은 양쪽 180초였고, 행동 명령 출력은 기준 1,983개에서 후보 1,260개로 줄었다. 후보의 바나나 우선 경로는 중앙값 0.145초였다. 기존 경로에서 증가한 지연이 점수 변화에 미친 영향은 별도 대조가 필요하다. 원자료는 팀 서버의 `banana-first-0947/latency-diagnostics.md`와 회차별 원본에 있다.

후보의 투입 실패 5회 중 2회는 물체가 목표 중심에서 수평 22cm 이상 떨어진 채 끝났고, 2회는 7cm 이내까지 접근한 뒤 접촉이 끊겨 다시 멀어졌다. 한 번은 종료까지 목표 근처에서 접촉을 유지했다. 별도 비공개 노란 블록 2호도 기존 분기보다 큐브 정리에서 ⅔점, 작은 버터에서 1점을 잃었다. 작은 버터는 16.06cm 들었지만 목표 통 중심에서 수평 10.02cm 떨어진 채 끝났다. 대표 실패·성공 영상, 시각, 채점 신호는 팀 서버의 `~/demo_gen/robolab_dec07/banana-first-0947/failure-training-index.md`에서 확인할 수 있다.

**12:21 KST 새 배치 확인 결과.** 공식 최고 43.33% 원본과 바나나 우선 후보를 새 시드 12077~12079에서 18/18회 비교했다. 세 배치에서 바나나 먼저 부분 점수는 기준 0·0·0, 후보 0·0·0.5였다. 최초 비교의 목표 개선이 새 배치 1개에서만 재현돼 사전에 정한 최소 2개에 미달했다. 큐브 먼저 합계는 0→0.5, 겨자는 2→3이었다. 세 과제 합계 2→4 중 1.5점은 대조 과제에서 얻었다. 신규 후보 제출은 보류하며 독립 시드 12076은 미사용으로 남겼다. 같은 비공개 12과제 재실행이나 공식 접수 없이 팀 서버에서 진행해 추가 크레딧 사용은 0이다.

세 과제 모두 동일 시드의 두 모델 간 초기 자세 최대 차이는 0이었다. 서로 다른 시드 조합 3개 × 과제 3개의 목표물 XY 거리도 모두 구분됐다. 첫 기준 모델 시도는 RTX 장면 로딩 지연으로 채점 전 중단하고 동일 설정에서 정상 재실행했다. 새 배치의 큐브·겨자 호출 RTT 중앙값은 원본 0.321~0.322초, 후보 1.103~1.104초였고, 바나나 우선 경로는 0.145초였다. 세 큐브 먼저 회차가 모두 60초 시뮬레이션에서 끝났고 행동 명령은 원본 1,991개, 후보 1,260개였다. 점수·좌표·회차별 지연은 팀 서버의 `~/demo_gen/robolab_dec07/banana-confirm-12077-79-z6yBqc/`에 보관했다. [시드별 점수표](superpowers/plans/2026-12-07-daily-actions.md)

**12:22 KST 기존 경로 대조.** 최고 이미지, π0.5를 탑재한 채 항상 기존 경로만 선택하는 대조 이미지(로컬 ID `2b002c6394d3`), 공식 큐브 이미지에 네 부문의 동일 관측을 각각 두 번 재생했다. 세 이미지 모두 셰이커 집기 관측에서 8개 행동과 같은 첫 명령을 반환했다. 다른 세 관측에서는 모두 15개 행동을 반환했으나 최고는 0.304~0.312초, 기존 경로 전용 대조는 1.082~1.106초, 큐브 이미지는 1.058~1.104초였다. 대조 8세션 모두 기존 정책으로 분기했다. 특정 지시가 π0.5를 호출하지 않아도 기존 정책의 지연이 늘어나는 현상이 재현됐다. 서버 난수와 오프로딩 효과를 분리하지 않아 점수 손실의 원인·크기는 미확정이다. 네 관측의 해시와 첫 관절·그리퍼 차이는 팀 서버의 `~/demo_gen/robolab_dec07/fallback-control-iaz4ua/three-arm.csv` 및 같은 디렉터리의 `control.jsonl`에 있다.

**서버 사용.** 11:32~12:21 A5000 24GB 두 장을 각각 정책(GPU 0)과 시뮬레이터(GPU 1)에 배정했고, 12:21~12:22에는 GPU 0에서 기존 경로 대조를 진행했다. 12:22 종료 확인 시 두 GPU 연산 사용률은 0%, 시스템 RAM 가용량은 약 43GiB, 디스크 여유는 약 15GiB였다.

### 12월 7일 오후 · 투입 교정과 추론 지연 병렬 실험

로컬 A5000 두 장에서 GPU 0은 기존 바나나 후보와 수정 후보의 추론을, GPU 1은 실패 장면에서 새 교정 시연 수집을 맡았다. CPU에서는 시각별 관절·그리퍼 명령, 물체 접촉 및 투입 플래그를 손목 영상과 정렬했다.

- **새 교정 시연 2회.** 기존 후보가 바나나를 잡고도 넣지 못한 시드 12077·12078의 저장 행동을 재생하고, 잡은 상태에서 물체 위치를 보는 시뮬레이터 전문가로 전환했다. 전문가가 그릇 위 정렬·하강·개방·손 빼기를 수행한 뒤 두 회차 모두 바나나 투입 플래그와 부분점수 0.5를 확인했다. 12077은 전환 시 원본과 바나나 위치가 4.0mm 달랐고, 12078은 측정한 물체·관절 상태가 일치했다. 전체 순서 과제를 완료하거나 학습 모델이 독립적으로 성공한 결과는 아직 없다. 실제 카르테시안 전문가 명령 191개, 세 시점 영상 및 원본과의 대조는 팀 서버의 `~/demo_gen/robolab_dec07/placement-corrections-1401-enoOrZ/`에 보관했다.
- **블록 상주 수 비교.** 기존 후보(텍스트 블록 36개를 CPU에서 읽음)와 마지막 4개를 GPU에 유지한 수정 후보를 같은 A5000에서 비교했다. 후보별로 워밍업 8건, 단일 요청 32건, 빈 식별자 혼합 12세션 × 3라운드 36건을 완료했다. MolmoAct2 단일 응답 중앙값은 1.087→1.004초, 단일 p95는 1.127→1.157초였다. 혼합 p95는 6.487→5.951초, 최대는 6.597→6.250초, 최대 메모리는 20,718→21,498MiB였다. 두 설정 모두 12세션이 실제 겹쳤고 오류·빈 행동·15초 초과가 0이었다. GPU 1 동시 부하와 정책 내부 난수가 달라 블록 상주가 개선폭 전체를 설명하는지는 미확정이다. 원자료는 팀 서버의 `~/demo_gen/robolab_dec07/block-residency-ab-1401-NJk1Mi/`에 있다.
- **품질 판정.** 수정 후보의 로컬 이미지 ID는 `sha256:0b716bc2d6765a89c5772bcb7f5c09bebae156d14d7ec50183c79d43f6e35880`다. 공식 최고 이미지와 시드 12080~12082에서 18회 비교하도록 14:07에 착수했다. 지연 실험에서 평가한 이미지와 동일한 로컬 ID를 사용한다. 실행 결과 경로는 팀 서버의 `~/demo_gen/robolab_dec07/residency-quality-OjtCoG/`다.

### 12월 7일 15:10 KST · 교정 시연과 수정 후보 검증

- **교정 시연.** 실제 시뮬레이터가 적용한 7축 관절 목표와 그리퍼 명령을 5회 기록했다. 바나나 12077은 원래 실패하던 첫 투입을 회복해 0.5점으로 마쳤다. 관절 목표 106개를 세 카메라의 프레임과 대조해 학습용으로 보존했다. 같은 시드의 앞선 카르테시안 파일럿과 중복 집계하지 않았다. 큐브 12074는 그릇 중심 정렬과 성공 사례의 놓기 위치를 사용한 두 시도 모두 두 번째 큐브 투입에 실패해 0.5점이었다. 겨자 12073은 기하학 전문가, 같은 시드의 성공 회차에서 이어받은 관절 명령 모두 0점이었다. 실패 네 회차는 성공 학습 자료에서 제외했다. 현장에서 측정한 증거는 팀 서버의 `~/demo_gen/robolab_dec07/placement-corrections-1401-enoOrZ/README.md`와 `joint-12077/joint-label-verification.json`에 있다.
- **수정 후보 B의 품질.** 팀 최고 이미지와 새 배치 18회, 미사용 시드 12076에서 6회를 비교해 24/24회를 채점했다. 바나나 먼저는 시드 12080·12081 각각 0→1, 12082는 1→1, 독립 시드 12076은 0→1이었다. 큐브 먼저는 네 배치에서 모두 0→0, 겨자는 모두 1→1이었다. 원자료는 `~/demo_gen/robolab_dec07/residency-quality-OjtCoG/{screen,holdout}.json`이다. 수정 후보의 실제 공식 평가 점수는 아직 없다.
- **고정 난수와 지연.** GPU 0에서 MolmoAct2의 동일 관측 4개를 A–B–B–A 순서로 112회 호출했다. 워밍업 16회와 본 측정 96회를 분리했다. 본 측정 48쌍 모두 실제 Gaussian 난수 해시와 첫 관절 명령이 일치했다. 사전 기준으로 GPU 1 동시 부하와 호스트 CPU까지 일치한 쌍은 0/48이어서 지연 차이를 블록 상주 효과로 확정할 수 없다. 15:10에 기존 A로 시드 12080~12082의 9회를 시작했다. B에서 이미 얻은 같은 배치와 경로별 지연·발행 행동 수·부분점수를 대조한다. 자료는 `residency-seeded-control/run-IjzjvY/RESULT.md`와 `residency-quality-OjtCoG/previous-candidate/`에 있다.
- **15:11 KST 레지스트리 등록 확인.** 15:10에 진행 중이던 등록을 마치고 태그·digest로 원격 이미지를 다시 읽었다. 매니페스트 digest는 `sha256:9e89284f054f34039d6f721cb987a6a38fa44b3b6709ef0d7df3e1d1846cfdfd`, 원격 설정 digest는 로컬 B 이미지 ID `sha256:0b716bc2d6765a89c5772bcb7f5c09bebae156d14d7ec50183c79d43f6e35880`와 일치했다. 09:00 이후 공식 접수 0건과 잔여 3회를 확인했다. 15:12에 해당 digest의 공식 제출 승인을 요청했다. 등록 증빙은 `residency-quality-OjtCoG/registry-staging.json`에 있다. [오늘 액션플랜](superpowers/plans/2026-12-07-daily-actions.md)

- **15:23:37 KST 수정 후보 B 공식 접수.** 사용자가 승인한 `banana-last4` 이미지를 `competition.sim_stage_2_v5`에 제출했다. 접수 ID는 `368455ed569de2a8`이며 접수 응답의 digest가 위에서 검증한 값과 일치했다. 공식 상태와 제출 목록에서 `pending`을 확인했다. 서울 날짜 기준 두 번째 제출이며 09:00 초기화 이후 1회 사용, 2회 남았다. 채점 완료 후 팀 최고 모델·오전 큐브 후보와 비교한다.

### 12월 7일 · banana-last4와 팀 최고 모델의 로컬 비교 및 공식 제출 이유

비교 기준은 팀 공식 최고 **43.33%**를 기록한 MolmoBot·MolmoAct2 분기 모델(`7779620e87e38fda`)이다. 제출한 **banana-last4**(`368455ed569de2a8`)는 “바나나를 먼저, 그다음 큐브를 그릇에 넣기” 지시를 π0.5에 보내고, 큐브 먼저·겨자 지시에는 기존 정책을 사용한다. MolmoAct2의 마지막 텍스트 블록 4개를 GPU에 유지한다. 이 지시를 선택한 근거는 과거 공식 RoboLab 표준에서 팀 최고 모델이 0점, π0.5 단독 모델이 1점을 받은 기록이다. [팀 최고 모델의 공식 성적](stage2-7779620e87e38fda.md) · [지시별 검토 기록](superpowers/plans/2026-12-07-daily-actions.md#오늘-남은-연구--실행-순서)

**로컬 비교 결과.** 표의 각 칸은 같은 배치에서 얻은 **팀 최고 모델 → 제출 모델**의 과제 점수다(회차당 0~1점). 새 배치 세 개에서 18회를 먼저 채점한 뒤, 미리 따로 둔 시드 12076에서 6회를 추가했다. 두 모델에 같은 지시를 주었고, 짝지은 12개 장면에서 측정한 초기 자세 차이는 모두 0이었다.

| RoboLab 과제 | 12080 | 12081 | 12082 | 12076 (독립 검증) | 4개 배치 점수합 |
|---|---:|---:|---:|---:|---:|
| 바나나 먼저 → 큐브 | 0 → 1 | 0 → 1 | 1 → 1 | 0 → 1 | **1 → 4** |
| 큐브 먼저 → 바나나 | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 | **0 → 0** |
| 겨자를 왼쪽 통에 넣기 | 1 → 1 | 1 → 1 | 1 → 1 | 1 → 1 | **4 → 4** |

**제출을 결정한 이유.** 사전에 정한 조건은 새 배치 3개 중 2개 이상에서 목표 점수가 오르고 두 대조 과제의 점수합이 각각 유지되는 것이었다. 후보는 이 조건을 충족했고, 독립 배치에서도 바나나 먼저가 0→1로 올랐다. 등록 이미지와 동일한 후보로 A5000 24GB에서 혼합 12세션을 3라운드 실행했다. 36개 요청 모두 유효한 행동을 반환했고 최대 응답시간은 6.25초였다. 오류와 15초 초과는 각각 0건이었다. 기존 비공개 12과제에는 이 바나나 지시가 없어, 개선이 공식 평가에서도 재현되는지 확인하기 위해 공식 기회 1회를 사용했다.

**공식 결과에서 확인할 점.** 로컬에서 얻은 3점의 순이득은 모두 바나나 먼저에서 나왔고, 큐브 먼저는 네 배치 모두 미해결이다. 과거 공식 제출 4건에서 바나나 먼저는 매번 210회 중 1회만 등장했다. 같은 구성이면 나머지 209회가 동점일 때 이 과제의 0→1 개선이 종합에 더하는 값은 약 **0.48%p**다. 공식 채점 후에는 해당 과제 점수, 나머지 과제의 손익, 네 부문의 종합을 함께 비교한다. 15:26 KST 조회 당시 공식 상태는 `pending`이었다.

팀 서버의 `~/demo_gen/robolab_dec07/` 아래에 회차별 점수·초기 자세(`residency-quality-OjtCoG/{screen,holdout}.json`), 부하 실측(`block-residency-ab-1401-NJk1Mi/summary.json`), 과거 공식·비공개 과제 출현 횟수(`official-instruction-coverage-2026-12-07.md`)를 보관했다.

### 12월 7일 바나나 후보 B 공식 최종 결과

제출 `368455ed569de2a8`(`banana-last4`)는 16:54:06 KST 마지막 부문을 마쳤다. 네 부문 210/210회가 채점됐고 회차 수로 가중한 **종합은 30.00%**다. 팀 최고보다 13.33%p, 오전 큐브 후보보다 3.13%p 낮다. [B 공식 결과](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=368455ed569de2a8) · [팀 최고 공식 결과](stage2-7779620e87e38fda.md)

| 공식 부문 | 채점 회차 | 제출 후보 B | 팀 최고 모델 | 오전 큐브 후보 |
|---|---:|---:|---:|---:|
| MolmoSpaces 표준 | 50 | 8.00% | 42.00% | 34.00% |
| MolmoSpaces lab | 55 | 47.27% | 60.00% | 38.18% |
| RoboLab 표준 | 50 | 22.00% | 23.99% | 21.17% |
| RoboLab lab | 55 | 40.00% | 45.45% | 38.18% |
| **종합** | **210** | **30.00%** | **43.33%** | **33.13%** |

**로컬 개선이 공식 평가에서 재현된 범위.** RoboLab 표준의 바나나 먼저는 팀 최고 0점에서 B 1점으로 올랐고 큐브 먼저는 양쪽 0점이었다. 바나나 먼저에서 얻은 1점은 전체 210회에서 약 +0.48%p에 해당한다. 나머지 49과제는 3개 개선·10개 하락·36개 동점으로, 점수합이 11.9967점에서 10.0000점으로 줄었다. 오렌지·라임 옮기기와 장난감 통에 넣기는 각각 1점, 바나나를 베이글 접시에 놓기는 0.5점 올랐고, 바나나를 일반 접시에 놓기는 1점 떨어졌다. 목표 과제를 포함한 RoboLab 표준의 순변화는 약 −1점으로, 부문 점수가 1.99%p 하락했다.

**가장 큰 손실은 MolmoSpaces 표준이었다.** 팀 최고가 성공한 21개 중 B가 유지한 것은 4개였고 새로 성공한 과제는 없었다. 감소한 17개 중 13개가 Droid Mini 두 과제군에 집중됐다. 집기는 7/9→1/9, 집어서 놓기는 8/9→1/9였다. 이 부문의 17건 감소만으로 종합 차이의 8.10%p가 설명된다. 하락의 원인은 이번 점수 비교만으로 확정할 수 없다. 22:00에는 기존 일정에 따라 복구 이미지의 별도 승인을 요청한다.

**오전 큐브 후보와의 비교.** B는 MolmoSpaces lab(38.18→47.27%), RoboLab 표준(21.17→22.00%), RoboLab lab(38.18→40.00%)에서 오전 후보를 앞섰다. MolmoSpaces 표준에서 성공이 17/50회에서 4/50회로 줄어 세 부문의 이득을 모두 합쳐도 종합은 33.13%에서 30.00%로 떨어졌다. 이번 제출은 바나나 순서 지시의 개선을 확인했지만, 팀 최고 모델이 풀던 집기·놓기 과제를 유지한다는 가설은 지지하지 못했다. [오전 큐브 후보 공식 결과](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=1d5347a05d8551a4)

## 12월 7일 후보 C와 Alpamayo 병렬 실험

**후보 C.** 바나나 우선 후보 B와 같은 체크포인트를 사용해 GPU 상주 방식을 바꾼 로컬 정책 이미지를 빌드했다. MolmoAct2 텍스트 블록 36개를 A5000 한 장에 계속 두고 지시에 따라 MolmoBot·π0.5를 교체한다. 세 경로를 번갈아 호출한 9개 요청 모두 행동을 반환했다. 첫 π0.5 전환 4.121초, 상주 후 0.142초, GPU 최고 사용량 21,226MiB였다. 로컬 이미지 ID는 `sha256:1ee0efa740ed479d9ccec965ae5ab005505dd433cee6c377fe3db9c91e7a1d06`이다. [빌드와 실행 방법](../docker/banana-resident/README.md)

**Droid Mini 재현.** 팀 최고와 C는 숟가락 #276, 셰이커 #173 집기에서 각각 2/2회 성공했다. C의 두 세션 모두 MolmoBot을 사용했다. B도 로컬 숟가락에서 성공해 공식 B의 해당 장면 실패는 재현되지 않았다. B 셰이커는 두 정책을 동시에 불러오는 동안 호스트 RAM·스왑 경합으로 실행 제한에 걸려 미채점이다. 원자료는 팀 서버의 `~/demo_gen/robolab_dec07/droid-mini-1704-v6zc2T/`에 있다. 숟가락의 첫 24개 관절·그리퍼 명령값은 팀 최고·B·C에서 같았다. 17번째 명령 발행부터 시각이 달라졌고, C는 접촉이 두 번 끊긴 뒤 세 번째 접촉에서 파지했다. 성공 시뮬레이션 시각은 팀 최고 9.274초, B 9.538초, C 18.646초였다. 셰이커에서 C와 팀 최고의 성공 시각 차이는 0.198초였다. 각 장면 한 회의 동작 추적으로는 지연의 인과관계를 확정하기 어렵다.

**Alpamayo 측정 설계.** NVIDIA의 자율주행 모델 Alpamayo 2 Edge를 로봇 영상 질문에 적용했다. 모델 리비전 `b92b6aa326bd3e2235db28f248ad5a30b5890e64`에서 가중치 두 파일(합계 5,302,442,268바이트)의 SHA-256을 확인했다. 12076·12080·12081 세 배치에서 두 정책이 남긴 리플레이를 사용했다. 투입 여부는 마지막 네 시점의 영상과 시뮬레이터 투입 기록을 대조한다. 처음 들어 올린 물체는 접촉하며 초기 높이보다 3.5cm 이상 오른 상태가 3프레임 지속되는 첫 구간으로 정했다. 해당 구간으로 잘라 놓은 영상에서 물체를 구별하는 시험이며, 전체 영상에서 들어 올리는 순간을 찾는 능력은 별도 측정이 필요하다. 각 질문의 두 정답 유형은 3건씩이고 정답·시뮬레이터 상태를 모델 입력에서 제외했다. NVIDIA 구현이 요구하는 카메라 슬롯 6개에 손목·외부 카메라 영상 3개를 각각 두 번 넣었다. [모델 카드](https://huggingface.co/nvidia/Alpamayo2-Edge) · [공식 추론 구현](https://github.com/NVlabs/alpamayo2-edge)

**동시 처리.** 후보 C는 준비 호출 8건, 단독 32건, 혼합 12세션 36건에서 모두 유효한 행동을 반환했다. 혼합 시험의 응답시간 95백분위는 B 5.95초→C 12.23초, 최댓값은 6.25→12.95초, 처리량은 초당 1.97→1.06요청이었다. MolmoAct2 단독 응답 중앙값은 1.004→0.312초로 짧아졌다. GPU 최고 사용량은 C 21,230MiB였다. 단독 추론을 빠르게 만든 가중치 상주 방식은 서로 다른 정책 요청이 겹치면 대기 시간을 늘렸다. 팀 서버 기록은 `~/demo_gen/robolab_dec07/c-serving-banana-check-RaSoUy/serving/1ee0efa740ed-rpuP/`에 있다.

**Alpamayo 결과.** 바나나의 그릇 투입 여부는 5/6건을 맞혔다. 실제 투입 성공 3건 중 2건, 미투입 3건 모두를 맞혔으며 시드 12076에서 투입 성공을 놓쳤다. 처음 들어 올린 물체는 3/6건을 맞혔다. 바나나는 3/3, 큐브는 0/3이었고 큐브 오답 3건 중 2건은 요청한 두 선택지와 다른 답이었다. A5000 가중치 로드 4.20초, 질문별 전처리와 생성 중앙값 1.95초(1.59~2.74), GPU 전체 최고 사용량 6,763MiB를 기록했다. 같은 세 배치에서 추출한 12개 영상 질문이므로 다른 배치로 일반화되는지는 미검증이다. 실험은 로컬에서 진행했고 대회 크레딧 사용은 0이다. 로봇 행동 정책으로 연결하거나 미세조정한 단계는 아니다. 영상 판독 보조로 검토할 범위는 그릇 투입 여부이며, 큐브 파지 순서를 판단하는 용도는 보류한다. 정답 원자료와 코드·생성 응답은 팀 서버 `~/demo_gen/robolab_dec07/alpamayo2-edge-1726-P0cfsx/` 및 `~/demo_gen/robolab_dec07/alpamayo-vqa-runtime/`에 있다.

**팀 최고와 바나나 폐루프 직접 비교.** 같은 지시와 카메라, 추론 시간 차감 조건을 사용했으며, 초기 로봇 관절·그리퍼·세 물체의 위치와 자세는 각 배치 내 세 모델에서 일치했다. 두 배치 사이의 바나나 초기 위치는 2.50cm 차이였다. 새로 고정한 12083에서 C1의 개선은 팀 최고 대비 1점이고, B와는 동점이다. 각 배치·정책당 1회씩 측정했다.

| 바나나 먼저, 큐브 다음 | 팀 최고 | B | C1 |
|---|---:|---:|---:|
| 12076 · 기존 확인 배치 | 0 | 1 | 1 |
| 12083 · C1 사전 지정 배치 | 0 | 1 | 1 |

**C2 장애 복구.** C1에서 π0.5 프로세스가 사라지면 뒤따르는 MolmoBot 요청도 실패하는 것을 확인했다. C2는 원래 워커 프로세스의 종료를 Linux pidfd로 확인하고, 종료된 워커의 요청에는 오류를 표시하면서 다른 정상 경로의 호출을 허용한다. 학습 가중치와 지시 분기는 C1과 같다. 로컬 이미지 ID는 `sha256:c1baee9136c0c82d9895976311401fd9773eb6d06c96348effbac5e264f5dceb`이다.

**C2 실측.** 정상 요청 76건 모두 행동을 반환했다. 혼합 12세션 36건의 95백분위는 7.75초, 최장 9.22초, GPU 최고 21,226MiB였다. C1과 C2의 동시 요청 순서와 호스트 부하가 같다는 보장은 없어 지연 차이를 장애 복구 변경의 효과로 해석하지 않는다. C2는 C1 개발에서 이미 본 12083에서 1점을 재현했다. 시뮬레이션 10.17초에 바나나를 잡고 26.23초에 투입했으며, 33.23초에 큐브를 잡고 37.03초에 투입했다. 같은 배치의 팀 최고는 0점, B·C1은 각 1점이었다. 두 별도 C2 인스턴스에서 π0.5 또는 MolmoBot을 강제로 종료했다. 종료된 경로 요청에는 각각 0.006·0.013초에 오류가 돌아왔고, 양쪽 경우 모두 다른 두 경로는 유효 행동을 반환했다. 종료한 워커의 재가동은 컨테이너 재시작이 필요하다. 원자료는 `~/demo_gen/robolab_dec07/banana-resident-c2-recovery-KRllAT/`다.

**미사용 배치 선정.** MolmoSpaces 표준 2장면과 RoboLab 표준 4장면을 팀 최고·C2 비교에 사전 지정했다. 오늘 Droid Mini 진단과 VQA 녹화·12076~12083 배치는 제외했다. MolmoSpaces lab의 droid-sim-v0 장면 팩과 RoboLab lab 55개 과제의 공개 호환 클래스가 로컬에 없어 두 lab 부문은 미측정 상태다. 표준 부문 점수만으로 네 부문 가중 점수를 추정하지 않는다. 사전 지정 파일은 `~/demo_gen/robolab_dec07/four-track-holdout-1738-0WzlRn/manifest.json`, SHA-256 `dc3b539dd723a92cbfe0ccc05902f334b17fbf4efec631f966750a7fe77b3c36`이다.

**사전 지정한 표준 부문 결과.** C2와 팀 최고를 미사용 장면 6개에서 한 번씩 실행해 12/12회를 채점했다. MolmoSpaces 표준의 주전자 집기와 주걱을 그릇에 놓기는 두 모델 모두 2/2점이었다. RoboLab 표준 네 장면의 점수합은 팀 최고 0/4점, C2 0.5/4점이었다. C2는 새 바나나→큐브 배치에서 바나나를 투입하고 큐브를 잡았지만 큐브 투입까지 인정받지 못했다. 베이글 접시·오렌지와 라임·장난감 통은 양쪽 모두 0점이었다. 여섯 장면 원점수는 2.0→2.5/6이며, 이 표본으로 전체 대회 점수를 추정할 수 없다. 제출 판단의 남은 조건은 두 lab 부문의 비교다.

## 12월 7일 Alpamayo 로봇 행동 학습

사용자 요청에 따라 NVIDIA Alpamayo 2 Edge에 바나나→큐브 조작용 행동 출력층을 붙였다. 공식 체크포인트의 SigLIP2 영상 인코더와 프로젝터는 고정했다. 세 카메라의 현재 영상 특징과 현재 관절·그립으로 다음 시점의 7축 관절 절대 목표(rad)와 그리퍼 목표를 학습한다. 관절은 현재 자세에 대한 변화량으로 예측해 절대 명령으로 변환한다.

**학습 데이터.** RoboLab에서 기존 정책이 과제를 완주한 시연 16회·서로 다른 초기 배치 8개에서 768개 관측과 행동을 짝지었다. 세 카메라·관절·그립이 도착한 다음 66.67ms에 실제 발행된 첫 관절·그리퍼 목표를 원본과 대조했다. 학습 288행(4배치), 검증 192행(2배치), 시험 288행(2배치)이며 한 배치에서 나온 모든 영상과 행동은 같은 집합에 둔다. 바나나의 초기 위치 차이는 최대 4.27cm로, 이 데이터가 포괄하는 배치 범위는 좁다. 교정 시연 12077은 명령 발행 벽시계 시각을 확인할 수 없어 이 버전에서 제외했다. 시험용 918251·918252의 폐루프 결과는 체크포인트 선택에 사용하지 않는다.

**첫 학습 동작 확인.** 실제 학습 쌍 32개로 출력층을 35스텝 갱신하고 체크포인트를 다시 읽었다. 같은 훈련 입력의 손실은 0.2595에서 0.0668로 감소했다. Positronic의 정책 서버를 통해 저장된 로봇 관측을 보냈을 때 7개 관절·1개 그리퍼 목표를 반환했다. 독립 배치에서의 성능은 전체 데이터 학습·평가에서 따로 측정한다. [행동 출력층과 학습 코드](../scripts/alpamayo_action_head.py) · [로컬 정책 서버](../scripts/serve_alpamayo_action.py)

**연속 행동 학습 조건.** 한 번의 영상 관측에서 한 개의 행동을 예측하는 출력층을 먼저 학습한다. 그 가중치에서 출발해 다음 네 개의 관절·그리퍼 명령을 예측하는 출력층도 추가로 학습한다. 동일한 768개 관측을 사용하며, 실제 15Hz 명령이 끊긴 지점 이후는 손실과 채점에서 제외한다. 네 명령이 모두 유효한 관측은 학습 244/288개, 검증 161/192개, 시험 240/288개다. 두 버전 모두 검증 배치에서 선정한 체크포인트를 고정한 뒤 같은 새 시드 두 곳에서 비교한다. [연속 행동 학습 코드](../scripts/train_alpamayo_chunk.py)

**학습 및 오프라인 시험 결과.** Alpamayo의 영상 인코더·프로젝터에 있는 489,342,704개 매개변수는 고정했고, CPU로 현재 영상 2,304프레임을 처리했다. 원본 영상에서 같은 관측을 다시 계산했을 때 학습 입력과 24,576개 특징값이 일치했다. 검증 데이터로 한 행동 모델은 11번째 epoch, 네 연속 행동 모델은 13번째 epoch를 선택했다. 뒤 모델은 앞 모델의 체크포인트에서 이어서 학습했다.

| 미사용 시험 관측 288개 | 관절 평균 절대 오차(rad) | 그리퍼 평균 절대 오차(0~1 단위) |
|---|---:|---:|
| 현재 관절·그립 그대로 유지 | 0.01997 | 0.25469 |
| 로봇 상태만 학습한 모델 | 0.01901 | 0.19993 |
| Alpamayo 영상 + 상태, 한 행동 | 0.01920 | 0.22590 |
| Alpamayo 영상 + 상태, 네 연속 행동의 첫 행동 | 0.01932 | 0.22824 |

한 행동 모델은 현재 자세 유지보다 오차가 줄었지만, 상태만 쓴 대조보다 두 지표 모두 높았다. 같은 모델에 다른 관측의 영상을 섞으면 관절 오차는 0.02264rad, 그리퍼 오차는 0.43599로 증가했다. 영상에 반응하는 것은 확인됐으나, 영상을 넣는 방식 자체가 조작을 개선한다는 근거는 아직 없다. 네 행동의 유효한 시점 전체에서 관절/그립 오차는 0.02438/0.22547이며, 한 행동 예측을 네 번 반복한 대조는 0.02423/0.22758이다. 팀 서버의 실험 경로는 `~/demo_gen/robolab_dec07/alpamayo-action-train-ZUx8SZ/`이며 출력 가중치와 재학습용 마지막 optimizer 상태를 보관했다.

**그리퍼 오차 진단.** 검증 192개 중 직전 발행 명령이 있는 188개를 따로 살폈다. 한 행동 영상 모델은 개폐 전환을 7/21건 맞혀 상태만 쓴 대조의 3/21건을 앞섰다. 닫기 유지에서는 50/56건으로 대조의 55/56건보다 낮았고 평균 절대 오차도 0.186 대 0.118로 컸다. 다음 학습에서 직전 명령 정보를 쓸 경우 실제 정책 서버가 아는 발행 명령과 로봇이 실제 적용한 명령을 구별해야 한다. 검증 근거는 팀 서버 `diagnostics/grip-validation/validation.json`에 남겼다.

**직전 그리퍼 명령을 추가한 세 번째 학습.** 한 행동 모델을 출발점으로 직전 그리퍼 명령 한 값을 입력에 추가하고 학습 288행으로 12에폭 갱신했다. 검증 때는 각 구간 첫 상태를 초기화한 뒤 모델의 직전 예측을 다시 입력했다. 검증 에피소드 4개에서 오류나 정답값을 보지 않고 중앙에 가까운 실제 15Hz 연속 15프레임을 골랐다. 구간 첫 프레임을 제외한 56개 후속의 관절·그리퍼 오차는 상태만 사용 0.01792rad·0.04161, 원래 영상 모델 0.01555rad·0.08497, 직전 예측을 추가한 모델 0.01557rad·0.10458이었다. 56개가 모두 그리퍼 명령 유지 구간이라 개폐 전환 효과는 판단할 수 없다. 사전에 정한 두 지표 기준을 충족하지 못해 세 번째 가중치는 연구용으로 보관했다. 결과와 체크포인트는 실험 폴더 `training-history/validation.json`, `training-history/history.pt`에 있다.

**새 배치의 실제 조작 결과.** 사전 지정한 918251·918252에서 한 행동 모델과 네 행동 모델을 한 번씩 실행했다. 조건부 C2 대조는 첫 실패 배치 한 곳에서 한 번 실행했다. 다섯 회차 모두 채점됐고, 같은 배치에서 초기 관절·그립·세 물체 자세는 일치했다. 렌더링된 첫 RGB 영상의 평균 차이는 카메라별 1.47~2.32/255였다.

| 모델 | 918251 | 918252 |
|---|---|---|
| 한 행동 | 0점 · 바나나 접촉 없음 | 0점 · 바나나 접촉 없음 |
| 네 연속 행동 | 0점 · 바나나 파지 및 최대 8.34cm 상승, 투입 실패 | 0점 · 바나나 접촉 없음 |
| C2의 π0.5 경로 | 0.5점 · 바나나 투입 및 큐브 파지, 큐브 투입 실패 | 미실행 |

네 행동 모델은 918251에서 시뮬레이션 9.30초에 바나나를 잡았고, 들어 올린 상태에서 그릇 중심과 수평 6.58cm까지 접근했다. 마지막 접촉은 50.63초에 그릇 중심으로부터 22.74cm 떨어진 곳에서 끝났다. 같은 배치에서 C2는 12.03초에 바나나를 잡고 16.83초에 그릇 투입까지 완료했다. 918252에서는 두 Alpamayo 모델 모두 바나나에 접촉하지 못했다. 후속 시연에서 우선 구분할 행동은 초기 접근과 파지 후 운반·방출이다. 책임 있게 비교할 수 있는 범위는 이 지시와 두 배치이며, 현재 Alpamayo를 공식 제출 후보로 채택하지 않았다. 로컬 전용 학습·검증에 사용한 대회 크레딧은 0이다. 팀 서버의 `~/demo_gen/robolab_dec07/alpamayo-action-train-ZUx8SZ/closed-loop/CLOSED-LOOP-RESULT.md`에 점수·행동·시각·메모리 원자료를 연결했다.

## 12월 7일 C2 공식 제출

서울 19:42:38에 사용자 승인을 받아 C2를 공식 2단계 평가 `competition.sim_stage_2_v5`에 한 번 접수했다. 제출 ID는 `3329f01e6ad6b564`다. 레지스트리 digest `sha256:147002aa5b9d41707ba03b71ee1face0e6ad649b6afebdf4053394acb4079710`의 구성 ID가 로컬 실측 이미지 `sha256:c1baee9136c0c82d9895976311401fd9773eb6d06c96348effbac5e264f5dceb`와 일치했다. 압축 크기는 40,340,077,133바이트다.

접수 직후 대기열은 7번째였고 네 부문 모두 `pending`이었다. 09:00 초기화 이후 B와 C2 두 건이 제출 목록에 있어 공식 한도는 1회 남았다. 22:00 팀 최고 복구 이미지에는 별도 승인이 필요하다.

20:08 서울 시각에 공식 상태가 `running / evaluating`으로 바뀐 것을 확인했다. MolmoSpaces 표준·lab은 실행 중이고 RoboLab 표준·lab은 대기 중이었다.

20:30 서울 시각에 C2의 공식 MolmoSpaces 표준은 19/50회 성공(38.00%), lab은 31/55회 성공(56.36%)으로 채점을 마쳤다. 팀 최고 모델의 표준 21/50회와 lab 33/55회보다 각각 2회 적었다. RoboLab 표준·lab은 모두 채점 중이며 완료 회차는 각각 0/50회, 0/55회였다. [팀 최고 공식 점수](stage2-7779620e87e38fda.md)

21:10 서울 시각에 RoboLab 표준 50회 채점 완료를 확인했다. C2의 부분점수 포함 평균은 32.49%로 팀 최고 모델의 같은 부문 23.99%보다 8.50%p 높았다. 210회 중 155회가 끝났고 RoboLab lab은 0/55회 완료로 실행 중이었다.

### C2 공식 최종 결과

21:30 서울 시각에 네 부문 모두 `finished`임을 확인했다. 부문별 원점수에 회차 수 50·55·50·55를 적용한 종합은 **42.50%**다. 오늘 오전 큐브 후보(33.13%)와 오후 후보 B(30.00%)를 앞섰고, 팀 최고(43.33%)와의 차이는 −0.83%p다. [공식 제출 리플레이](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=3329f01e6ad6b564)

| 부문 | 채점 회차 | C2 | 팀 최고 |
|---|---:|---:|---:|
| MolmoSpaces 표준 | 50 | 38.00% | 42.00% |
| MolmoSpaces lab | 55 | 56.36% | 60.00% |
| RoboLab 표준 | 50 | 32.49% | 23.99% |
| RoboLab lab | 55 | 41.82% | 45.45% |
| **종합** | **210** | **42.50%** | **43.33%** |

210회 점수 합계에서 RoboLab 표준은 팀 최고보다 4.25점 늘었고, 다른 세 부문은 각각 2점씩 줄었다. 전체 차이는 −1.75점이다. 팀 서버의 `~/demo_gen/robolab_dec07/c2-official/final-scores.json`에 부문별 공식 원점수와 완료 회차를 저장했다.

**RoboLab 표준에서 무엇이 달라졌나.** 팀 최고와 같은 과제 이름으로 50개를 맞춰 보니 부분점수가 오른 과제는 7개, 내린 과제는 5개, 동점은 38개였다. 완전 성공은 5/50회에서 9/50회로 늘었다. 바나나와 큐브의 순서에 따라 결과가 달라져 공식 결과 파일의 평균 부분점수(`mean_subtask_score`)와 성공 횟수(`successes/trials`)를 함께 기록한다.

| RoboLab 표준 과제(모델별 1회) | 팀 최고 · 부분점수 / 성공 여부 | 후보 B | C2 |
|---|---:|---:|---:|
| 바나나 먼저, 큐브 다음 | 0.0 / 실패 | 1.0 / 성공 | 1.0 / 실패 |
| 큐브 먼저, 바나나 다음 | 0.0 / 실패 | 0.0 / 실패 | 1.0 / 성공 |

C2는 목표였던 바나나 먼저 과제에서 팀 최고보다 부분점수 1점을 더 얻었다. 공식 채점기가 이 회차의 완전 성공을 0회로 기록한 이유는 점수 파일만으로 확인할 수 없다. 반대 순서에서도 1점을 얻었고 이 회차는 완전 성공이었다. C2에서 반대 순서는 기존 정책이 처리한다. 따라서 RoboLab 표준의 이득 전체를 바나나 전용 π0.5 분기의 효과로 돌릴 근거는 없다.

**로컬과 공식 평가의 차이.** 공개 진단 장면의 그릇 집기(`pick-561`)는 팀 최고와 C2가 로컬·공식 모두 성공했다. 병을 그릇 위에 놓기(`pick-place-280`)는 로컬에서 두 모델 모두 성공했지만, 공식에서는 팀 최고만 성공했다. 또한 MolmoSpaces 표준·lab과 RoboLab lab은 각각 팀 최고가 실패했던 2개 장면에서 새로 성공하고, 팀 최고가 성공했던 4개 장면에서 실패했다. 두 진단 장면의 로컬 성공만으로 기존 집기·놓기 성능이 보존됐다고 판단하기 어려웠다. 다음 재현에서는 `pick-place-280`에서 첫 접촉·파지·방출 중 어느 단계부터 결과가 갈리는지 비교한다.

**복구 후보와의 비교.** C2는 팀 최고 이미지의 최고 기록(43.33%)보다 0.83%p 낮고, 같은 이미지의 이전 복구 제출(41.78%)보다 0.72%p 높다. 22:00 복구 승인 요청에는 이 세 실측값을 함께 제시한다. 과제별 원본 지표는 같은 실험 폴더에 제출 ID별 `*-per-task.json`으로 보관했다. [이전 복구 공식 결과](stage2-2792eb942c50c57c.md)

### 팀 최고 모델과의 로컬 비교

비교 기준은 공식 종합 **43.33%**를 받은 MolmoBot·MolmoAct2 모델(제출 `7779620e87e38fda`, 로컬 이미지 `1ab56721a518`)이다. C2는 기존 집기·놓기 지시에서 같은 모델 선택 규칙을 쓰고, ‘바나나를 먼저, 그다음 큐브를 그릇에 넣기’에는 π0.5 DROID를 사용한다. 새 가중치 학습 없이 MolmoAct2의 텍스트 블록 36개를 GPU에 유지하고 MolmoBot과 π0.5를 필요에 따라 교체했다. [팀 최고 공식 성적](stage2-7779620e87e38fda.md) · [C2 구현과 실측](../docker/banana-resident/README.md)

8개 장면에서 모델별로 각 1회씩, 총 16회를 채점했다. 각 쌍은 같은 초기 물리 상태와 카메라 순서에서 시작했다. 첫 6개는 평가 전에 정한 미사용 표준 장면이다. 이 6쌍에서 녹화 영상의 첫 프레임을 복원해 비교했을 때 픽셀값에는 차이가 있었다. 마지막 2개는 이전 후보 B가 공식 평가에서 실패하고 팀 최고는 성공했던 공개 Droid Mini 장면으로, C2가 기존 집기·놓기 성능을 유지하는지 확인하려고 골랐다.

| 평가 구분 | 장면 · 과제 | 팀 최고 | C2 | 관찰 |
|---|---|---:|---:|---|
| MolmoSpaces 표준 | M-287 · 주전자 집기 | 1 | 1 | 둘 다 성공 |
| MolmoSpaces 표준 | M-131 · 주걱을 그릇에 놓기 | 1 | 1 | 둘 다 성공 |
| RoboLab 표준 | R-713541 · 바나나 먼저, 큐브 다음 | 0 | 0.5 | 팀 최고는 바나나 파지에 실패. C2는 바나나를 넣고 큐브를 잡았으나 큐브 투입은 미완료 |
| RoboLab 표준 | R-713542 · 바나나를 베이글 접시로 옮기기 | 0 | 0 | 둘 다 0점 |
| RoboLab 표준 | R-713543 · 오렌지 또는 라임 옮기기 | 0 | 0 | 둘 다 0점 |
| RoboLab 표준 | R-713544 · 장난감을 통에 넣기 | 0 | 0 | 둘 다 0점 |
| MolmoSpaces 추가 진단 | pick-561 · 그릇 집기 | 1 | 1 | 성공까지 팀 최고 9.274초, C2 9.340초 |
| MolmoSpaces 추가 진단 | pick-place-280 · 병을 그릇 위에 놓기 | 1 | 1 | 성공까지 팀 최고 22.672초, C2 22.540초 |

**사전 지정한 6개 장면의 점수 합계는 팀 최고 2.0점, C2 2.5점**이었다. 추가 진단 2개는 양쪽 모두 2.0점이었다. 표의 성공 시간은 시뮬레이션 시간이다. 두 lab 부문은 장면·과제 파일이 없어 로컬에서 측정하지 못했다.

### C2를 제출한 이유

1. **목표 과제에서 개선을 관찰했다.** C2는 개발에 쓰지 않은 바나나→큐브 장면에서 바나나를 17.97초에 용기에 넣고 25.63초에 큐브를 잡아 0.5점을 얻었다. 분기한 정책이 어느 동작까지 개선했는지 확인할 수 있었다.
2. **기존 성공을 잃을 위험을 점검했다.** 직전 후보 B는 공식 MolmoSpaces 표준에서 팀 최고 21/50회보다 낮은 4/50회를 기록했다. C2는 위 MolmoSpaces 4개 장면에서 팀 최고와 함께 모두 성공했다. 각 장면을 한 번씩 측정했으므로 확인한 범위는 이 네 장면까지다. [후보 B 공식 손실 분석](#12월-7일-바나나-후보-b-공식-최종-결과)
3. **제출 이미지가 동시 요청을 처리했다.** A5000 24GB 한 장에서 준비 호출 8건, 단일 요청 32건, 혼합 12세션 요청 36건 모두 유효한 행동을 반환했다. 혼합 요청의 95백분위 응답은 7.75초, 최장은 9.22초였으며 15초 초과는 0건이었다. GPU 메모리 최고 사용량은 21,226MiB였다.

사용자는 두 lab 부문이 미측정인 상태에서 공식 제출을 승인했다. 이번 제출에서 확인할 질문은 바나나 순서의 이득이 공식 과제에서도 재현되는지, 그리고 MolmoSpaces 집기·놓기와 양쪽 lab 점수를 포함한 종합 성적이 기존 43.33%를 넘는지다.

팀 서버 원자료는 `~/demo_gen/robolab_dec07/` 아래에 있다. 사전 지정 6쌍은 `four-track-holdout-1738-0WzlRn/pair-results.csv`, 진단 2쌍의 점수와 시간은 `c2-droid-public-pair-IFb0Tx/results.csv`, 부하 실측은 `banana-resident-c2-recovery-KRllAT/summary.json`, 제출 증빙은 `c2-official/`에 보존했다.

## 12월 7일 Alpamayo 네 행동 모델 후속 학습

19:52 서울 기준으로 1차 모델의 체크포인트 `training-chunk/vision_state/best.pt`에서 후속 실험을 시작했다. 1차 모델은 앞선 두 배치에서 모두 0점이었다. 한 배치에서는 바나나를 8.34cm 들고도 투입에 실패해, 이번에는 기존 학습 시연에서 접근·운반·놓기 구간을 구분해 사용하는 방법을 시험한다. 영상 인코더는 고정하고 네 연속 행동을 예측하는 출력층을 갱신한다. [1차 학습과 조작 결과](#12월-7일-alpamayo-로봇-행동-학습)

19:53에 조작 평가용 새 배치 `8261057`, `8261058`을 고정했다. 학습 전후 모델을 배치마다 한 번씩 실행하고 순서는 두 번째 배치에서 뒤집는다. 검증 데이터에서 관절·그리퍼 오차를 비교하고, 실제 시뮬레이션에서는 바나나 파지·투입과 최종 점수를 기록한다. 기존 검증·시험 시연 및 과거 조작 평가 배치 `918251`·`918252`는 학습에 쓰지 않는다. 팀 서버의 후속 학습 폴더는 `~/demo_gen/robolab_dec07/alpamayo-phase-followup-nYScH7/`, 조작 평가 계획은 `~/demo_gen/robolab_dec07/alpamayo-phase-eval-EoWfou/preregister.json`이다.

**학습 데이터.** 기존 학습 배치 4개(12071·12073·12076·12080)의 성공 시연 6회에서 첫 학습에 포함되지 않았던 489개 시점의 관측과 실제 발행 명령을 추가했다. 기존 288개와 합쳐 총 777개이며, 바나나 접근·운반·놓기는 각각 131·180·66개, 큐브는 87·95·34개, 그 밖의 시점은 184개다. 시뮬레이터의 접촉·위치·과제 진행 기록은 학습 시점을 고르는 데 사용한다. 정책이 추론할 때 쓰는 입력은 기존과 같은 카메라 영상 3개와 현재 관절·그리퍼 상태다. 새로 늘어난 것은 같은 시연 안의 관측 수이며, 물체의 초기 배치 수는 4개다.

**체크포인트와 검증.** 원본 출력층에서 14에폭을 추가 학습했다. 각 시점의 가중치에는 실제 구간 빈도와 구간별 균등 비중을 절반씩 반영했다. 사전에 정한 마지막 에폭을 저장하고 두 모델을 같은 검증 배치 2개(시연 4회, 관측 192개, 유효한 명령 687개)에서 비교했다. `phase4.pt`의 SHA-256은 `f3cd1a582b8adec7a83b279e53b29642e28b87888cbd40f552abce46b2a3841e`이다. 원점수와 구간별 표본 수는 후속 학습 폴더의 `validation.json`에 있다.

| 검증 지표 | 1차 네 행동 모델 | 후속 모델 |
|---|---:|---:|
| 전체 관절 평균 절대 오차(rad) | 0.023811 | 0.023952 |
| 전체 그리퍼 평균 절대 오차 | 0.147975 | 0.147222 |
| 운반 구간 그리퍼 평균 절대 오차(103개 명령) | 0.21896 | 0.17336 |
| 놓기 구간 그리퍼 평균 절대 오차(52개 명령) | 0.21948 | 0.24322 |
| 그리퍼 개폐 전환 정확도(148개 명령) | 76.35% | 67.57% |

운반 중에는 시연의 그리퍼 명령에 가까워졌고, 놓기 구간과 개폐 전환에서는 오차가 커졌다. 19:56에 두 체크포인트를 고정한 뒤 새 배치의 시뮬레이션 조작 평가를 시작했다.

**새 배치에서의 실제 조작.** 20:07:56 서울 시각에 4회를 모두 채점했다. 첫 자세가 배치 내 두 모델에서 일치했고 추론 오류는 0건이었다. 각 모델은 배치마다 한 번씩 실행했다. 표의 최대 상승 높이는 장면 시작 1초 시점의 바나나 높이를 기준으로 계산했다.

| 새 배치 | 1차 네 행동 모델 | 후속 모델 | 최종 점수(1차 → 후속) |
|---|---|---|---|
| 8261057 | 34.43초에 파지 기록, 최대 0.67cm 상승 | 바나나 접촉 없음 | 0 → 0 |
| 8261058 | 29.90초에 파지 기록, 최대 0.32cm 상승 | 10.57초에 파지, 최대 6.93cm 상승. 든 상태로 그릇 중심에서 수평 11.42cm까지 접근 | 0 → 0 |

**판정.** 두 모델 모두 바나나를 그릇에 넣은 배치가 0/2였다. 한 배치의 빠른 파지와 높이 개선은 다른 배치에서 재현되지 않았고, 최종 과제 점수도 오르지 않았다. 후속 체크포인트와 재현 코드는 연구용으로 보존하고 공식 제출은 보류한다. 같은 조건으로 다시 학습해 16개 출력층 텐서가 모두 일치함을 확인했다. 다음 데이터 후보는 바나나 투입에 성공하고 이후 큐브 투입에 실패한 별도 배치 12074·12079의 바나나 구간이다. 두 시연 모두 이번 학습·검증에는 쓰지 않았다. 로컬 대회 크레딧 지출은 0이며 평가가 끝난 뒤 두 GPU를 반환했다. 조작 원점수와 초기 자세 검증은 평가 폴더의 `summary.json`, 자원 반환은 `release.json`에 있다.

## 12월 7일 저녁 · 팀 최고와 π0.5의 동일 배치 비교

22:06~22:16 서울 시각에 공개 RoboLab 두 과제를 팀 최고(공식 43.33%)와 π0.5 단독으로 비교했다. 기본 지시문, 빈 로봇 식별자, 동일한 난수·시간 조건을 사용했고 과제별로 어느 모델을 먼저 실행할지 뒤집었다. 회차별로 새 정책 프로세스를 띄웠다. 두 쌍 모두 첫 명령 전 물체 자세·로봇 관절·그리퍼 값의 최대 차이는 0이었다. 첫 카메라 영상의 평균 절대 픽셀 차이는 255단계 기준 1.52~2.51이었다.

| 공개 과제 | 배치 | 팀 최고 | π0.5 단독 | 시뮬레이터 판정 |
|---|---:|---:|---:|---|
| 그릇을 회색 통에 넣기 | 713901 | 0 | 0 | 두 모델 모두 그릇을 잡았지만 통에 넣지 못했다. 종료 시 π0.5는 그릇을 계속 잡고 있었다. |
| 큐브 또는 바나나를 그릇에 넣기 | 713902 | 1 | 1 | 두 모델 모두 바나나를 그릇에 넣었다. |

과거 공식 평가 두 번에서 π0.5가 각각 앞선 과제였지만, 이번 각 1개 배치에서는 순점수가 늘지 않았다. 두 분기는 이번 후보에서 끈다. 그릇 넣기의 후속 교정 지점은 파지 이후의 운반·방출이다. 원자료는 팀 서버의 `~/demo_gen/robolab_dec07/pi05-two-task-2GDaup/pair-results.csv`와 `completion-check.json`에 보존했다.

22:17에 C2 기반 노란 블록 후보의 별도 검증을 시작했다. 이전 노란 블록 후보가 서로 다른 물체 배치 두 곳에서 팀 최고 대비 각각 0→1점을 얻었고, 겨자 대조에서 각각 1점을 유지한 기록을 근거로 골랐다. 새 이미지는 C2의 기존 가중치와 바나나 먼저 경로를 유지하며, 노란 블록을 빨간 블록 위에 올리는 명시적 지시를 π0.5 워커에 보낸다. 이미지와 검증 배치는 채점 전에 고정했다. [노란 블록 후보의 이전 결과](yellow-route-2026-12-06.md) · [새 후보 빌드와 선택 조건](../docker/skill-route/README.md)

### 노란 블록 후보와 팀 최고 모델의 로컬 비교

후보의 로컬 Docker 이미지 ID는 `sha256:3ad4db9931cb4d029487630dd5ef118cc94bd2416662b3580dcab5bf19aa45b6`이다. 공식 기록에서 노란 블록 쌓기는 팀 최고와 C2가 각각 0점(모델별 1회)이었다. 아래 비교는 새 후보가 해당 지시에 π0.5를 실제로 호출하는지, 기존에 성공하던 과제에서 점수를 유지하는지를 시험했다.

| 과제와 배치 | 팀 최고 | 새 후보 | 후보가 호출한 정책 | 확인한 결과 |
|---|---:|---:|---|---|
| 노란 블록을 빨간 블록에 쌓기 · 713914 | 0 | 1 | π0.5 | 같은 시작 자세에서 팀 최고는 파지에 실패했다. 후보는 시뮬레이션 14.90초에 잡고 29.57초에 쌓았다. |
| 겨자를 왼쪽 통에 넣기 · 713913 | 1 | 1 | MolmoAct2 | 기준과 후보를 같은 시작 자세에서 다시 실행해 양쪽 모두 성공했다. |
| MolmoSpaces 집기 · 287번 | 1 | 1 | MolmoBot | 같은 초기 상태의 보관된 팀 최고 기록과 후보의 새 실행을 비교했다. |

모든 비교에서 최초 물체·관절 상태가 검증 기준을 충족했다. 첫 카메라의 디코딩 영상에는 차이가 있었다. MolmoSpaces 후보의 첫 시도는 선택형 시간 기록 모듈을 불러오지 못해 에피소드 생성 전에 중단됐다. 같은 장면·이미지·15초 요청 제한으로 재실행해 엄격한 집기 성공 점수 1을 받았다. 이 재실행의 개별 요청 지연은 별도로 측정하지 않았다. 통합 검증 자료는 서버의 `~/demo_gen/robolab_dec07/skill-route-val-FPx5Bd/`에 보관한다.

**24GB 동시 부하.** 동일 이미지를 A5000 한 장에서 실행했다. 저장된 로봇 관측에 노란 블록 지시와 기존 정책용 지시를 섞어 실제 서버를 호출했다. 혼합 12세션의 36건 모두 유효한 행동을 반환했고, 최장 13.04초였다. 오류·빈 행동·15초 초과·의도와 다른 분기는 각 0건, 측정된 GPU 메모리 최댓값은 21,224MiB였다. 부하 시험 36건은 과제 성공률의 표본에서 제외한다. 원자료는 `~/demo_gen/robolab_dec07/skill-route-load-P6grWm/run-VUTBW4/summary.json`에 있다.

C2와 팀 최고의 공식 내역에서 이 노란 블록 과제는 RoboLab 표준 부문에 각 1회 있었고 두 제출 모두 0점이었다. C2의 기존 공식 210회에서 이 1회만 0→1로 바뀐다고 가정하면 종합 기여는 0.48%p, 환산치는 약 42.97%다. 팀 최고 43.33%를 넘으려면 다른 회차에서도 순점수를 더 얻어야 한다. 두 lab 부문은 로컬 장면을 확보하지 못해 종합 점수를 실측하지 않았다.

**같은 이미지에서 새 분기를 끈 대조.** 22:35에 같은 후보에서 `SKILL_ROUTES=none`만 적용해 배치 713914와 같은 지시를 한 번 더 실행했다. 서버 로그에서 MolmoAct2 선택을 확인했으나, 실행기가 사전에 정한 720초 안에 종료 점수와 자세 파일을 완성하지 못했다. 22:49에 GPU를 반환했다. 이 대조의 점수와 켰을 때의 차이는 결측값으로 남긴다. 원인은 미확정이다. 새 후보가 팀 최고보다 앞선 노란 블록 한 장면은 검증됐고, 같은 이미지에서 새 분기만 켜서 얻은 점수 차이는 이번 실험으로 분리하지 못했다. 원자료는 `~/demo_gen/robolab_dec07/skill-route-ablation-OHi3xT/ablation-results.json`에 있다. 이번 실험은 로컬에서 진행했으며 공식 접수와 대회 크레딧 사용은 각각 0건, 0크레딧이다.

## 12월 8일 오전 · 노란 블록 후보와 교정 데이터 점검

같은 노란 블록 후보와 배치 713914에서 분기를 켰을 때와 껐을 때의 전날 로그를 대조했다. 분기를 켠 실행은 정책 요청 21건에 응답했고, 시뮬레이션 30.47초에 이르러 최종 자세와 점수 1을 저장했다. 끈 실행은 기록된 17건 모두 응답했으며 가장 느린 왕복은 0.442초였다. 시뮬레이터는 335스텝(22.27초)까지 기록했고 에피소드는 미완료로 표시됐다. 정책·시뮬레이터 준비 뒤 시험 프로세스에 설정한 720초 제한에 도달했고, 종료 확인도 시간 안에 돌아오지 않았다. 최종 자세와 점수가 없어 이 실행만으로 새 분기의 효과나 정지 원인을 확정할 수 없다. 원자료는 팀 서버의 `~/demo_gen/robolab_dec07/skill-route-ablation-OHi3xT/partial-evidence.json`이다. [오늘 검증 순서](superpowers/plans/2026-12-08-daily-actions.md)

같은 날 아침 보관된 투입 교정 자료를 CPU로 검산했다. 원본·개입 후 채점 신호와 파일 해시, 카메라 영상 21개의 프레임 시각을 대조하고 실제 관절 명령을 기록한 5회에 기존 레이블 검증기를 다시 실행했다. 4개 배치에서 7회 개입해 바나나 2개 배치에서 첫 투입이 3회 성공했다. 큐브·겨자 교정 4회는 실패했고 전체 순서 과제를 완주한 교정은 0회였다. 12077 중복 기록을 제외한 성공 전문가의 카르테시안·그리퍼 명령은 두 배치에서 191개다. 이 가운데 실제 관절 목표와 영상을 연결해 π0.5 학습에 쓸 수 있는 성공 자료는 12077 한 배치의 106개 명령이다. **한 배치로는 서로 다른 배치에 걸친 학습·검증 비교가 불가능하다.** 다음은 12078의 성공 구간에서 관측 수신 시각, 명령 발행 시각과 적용한 관절·그리퍼 목표를 함께 다시 수집하는 일이다. 최종 평가에는 새 배치를 별도로 확보한다. 궤적별 근거와 분류는 팀 서버의 `~/demo_gen/robolab_dec08/placement-inventory-9a0prB/inventory.json`과 `SUMMARY.md`에 보존했다.

**08:26 동일 이미지 대조 결과.** C2 기반 노란 블록 후보에서 추가 분기만 끄고 배치 713914를 다시 실행했다. 분기를 끈 MolmoAct2는 시뮬레이션 60초 동안 파지에 실패해 최종 0점이었다. 분기를 켠 π0.5의 기존 실행은 14.90초에 파지하고 29.57초에 쌓아 1점이었다. 첫 명령 전에 비교한 물체·로봇 상태 14개는 정확히 일치했고, 첫 카메라 영상의 평균 절대 픽셀 차이는 255 기준 1.69~2.61이었다. 재실행은 900스텝과 정책 호출 45건을 마쳤고 가장 긴 응답은 0.413초였다. 전날 중단은 재현되지 않았다. 이 결과는 분기의 이득을 한 배치에서 확인한 것이며 종합 점수는 여전히 미측정이다. 서버 원자료는 `~/demo_gen/robolab_dec08/skill-route-ablation-713914-EDhXE2/ablation-results.json`과 `diagnostics-summary.json`이다.

미사용 배치 2개를 사전 지정해 팀 최고와 후보를 비교하는 추가 로컬 실험을 시작했다. 노란 블록 쌓기(889884206)는 후보를 먼저, 겨자 왼쪽 통에 넣기(893133375)는 팀 최고를 먼저 실행한다. 같은 지시와 초기 자세에서 시작했는지와 새 배치가 기존 배치와 실제로 다른지 확인한 뒤 모델별 종료 점수를 비교한다. 명세와 결과 저장 위치는 `~/demo_gen/robolab_dec08/skill-route-fresh-pair-s6wlm_10/`다. 이번 대조와 추가 비교에서는 대회 크레딧을 사용하지 않았다.

**08:39 미사용 배치 비교 결과.** 4회 모두 채점됐다. 노란 블록 쌓기(889884206)는 팀 최고 0점·후보 1점이었다. 후보는 π0.5로 13.97초에 잡고 31.23초에 쌓았다. 겨자를 왼쪽 통에 넣기(893133375)는 양쪽 모두 1점이었고 후보는 MolmoAct2를 사용했다. 두 쌍 모두 첫 명령 전 물리 상태가 일치했고, 첫 카메라 영상에는 차이가 있었다. 새 배치와 가장 가까운 과거 배치의 목표 물체 위치 차이는 사전 지정한 지표로 쌓기 27.50mm, 겨자 17.88mm였다. 정책 호출 90건 모두 15초 이내였고 최장 응답은 5.04초였다. 두 과제 각각 한 새 배치에서 얻은 RoboLab 표준 결과다. 두 lab 부문은 미측정이며 공식 종합 개선은 아직 판단할 수 없다. 08:39:30에 GPU를 반환했다. 원자료는 팀 서버의 `~/demo_gen/robolab_dec08/skill-route-fresh-pair-s6wlm_10/heldout-summary.json`에 보존했다.

## 12월 8일 · Alpamayo 바나나 투입 구간 후속 학습

팀 서버에서 Droid Mini #173을 검증하는 동안 Alpamayo 후속 실험의 데이터를 준비했다. NVIDIA Alpamayo 2 Edge의 영상 인코더는 고정하고, 12월 7일 학습한 네 행동 출력층(`phase4.pt`, SHA-256 `f3cd1a582b8adec7a83b279e53b29642e28b87888cbd40f552abce46b2a3841e`)에서 이어 학습한다. 12074에서는 시뮬레이션 13.967초, 12079에서는 26.833초에 바나나의 그릇 투입이 처음 인정됐다. 두 시연 모두 최종 0.5점이며, 이후의 큐브 실패 구간은 네 연속 명령 창에서도 제외한다. 바나나 투입 전 카메라 관측과 실제 발행된 7개 관절·그리퍼 명령이 연결되는 후보 시점은 각각 170개·330개다. 이 수는 최종 학습 표본 수와 구분한다. 두 배치는 이전 학습·검증·시험 배치와 구분되며 새 실험에서 학습 전용으로 사용한다. 감사 기록은 `~/demo_gen/robolab_dec08/alpamayo-segment-audit-8FUGnY/audit.json`이다.

두 체크포인트를 비교할 새 물체 배치 382591667·144031582를 별도로 고정했다. 두 모델에 같은 초기 상태를 주고 배치마다 실행 순서를 바꾼다. 바나나·큐브 파지와 투입, 회차별 최종 점수 및 첫 카메라 영상 차이를 확인한다. 학습 자료·체크포인트는 `~/demo_gen/robolab_dec08/alpamayo-banana-train-bbhvgB/`, 조작 비교 자료는 `~/demo_gen/robolab_dec08/alpamayo-banana-eval-c_i_yiw0/`에 저장한다.

같은 시간에 실행한 Droid Mini 셰이커 #173의 공식 조건 로컬 비교는 팀 최고 1점, 후보 B 1점이었다. 1,991개 초기 시뮬레이터 상태가 일치했고, 첫 파지 인정은 팀 최고 7.426초, B 7.492초였다. 첫 렌더링 영상에는 차이가 있었다. 기록은 `~/demo_gen/robolab_dec08/droid-shaker-173-2lwCdJ/comparison.json`이다.

**10:18 학습 완료.** 기존 관측 777개에 12074에서 50개, 12079에서 49개를 추가했다. 8개 시연의 총 관측 876개, 유효한 행동 레이블 3,154개이며 겹치는 명령을 한 번씩 세면 1,667개다. GPU 0에서 고정 영상 인코더로 추가 관측의 특징을 추출하고 CPU 두 스레드로 행동 출력층 50,144개 파라미터를 14에폭 학습했다. 1에폭에서 14에폭까지 가중 학습 손실은 0.15641→0.12527이었다. 최종 체크포인트 `phase4.pt`의 SHA-256은 `69976fb161e2eddfa867483eec6cbf310993257fe2bd6c154f15ce95f0e2e37f`이다. 기존 서빙 로더로 불러와 세 관측에 대해 각각 유한한 4×8 행동 출력을 확인했다.

| 같은 검증 시연 4회에서 측정한 항목 | 전날 모델 | 후속 학습 모델 |
|---|---:|---:|
| 전체 관절 평균절대오차 (rad, 유효 행동 687개) | 0.02395 | 0.02428 |
| 전체 그리퍼 평균절대오차 | 0.14722 | 0.14332 |
| 놓기 구간 그리퍼 평균절대오차 (유효 행동 52개) | 0.24322 | 0.21306 |
| 개폐 전환 정확도 (유효 행동 148개) | 67.57% | 63.51% |

검증 배치 12075·12081은 두 모델에 공통이다. 놓기 구간에서 실제 명령과의 평균 차이는 줄었지만, 전체 관절 오차는 조금 늘었고 개폐 전환 정확도도 낮아졌다. 시뮬레이터에서 물체를 실제로 넣는지는 독립된 배치에서 따로 측정한다.

학습은 동일 원자료로 다시 실행해 체크포인트 파일, 16개 상태 텐서와 검증 지표가 처음과 일치했다. 두 모델을 비교할 때는 시연 2개의 추가와 14에폭의 추가 학습이 함께 바뀌었으므로 데이터 추가만의 효과는 분리할 수 없다. 재현 검증은 학습 폴더의 `verification.json`에 있다.

병 놓기 #280의 기존 로그도 CPU에서 비교했다. 공식 점수는 팀 최고 1점·C2 0점, 로컬은 둘 다 1점이었다. 초기 물리 상태 2,953개 값은 일치했고 세 카메라의 첫 디코딩 영상에는 차이가 있었다. 두 모델 모두 8.152초에 병을 3cm 이상 들었고, C2는 팀 최고보다 0.264초 일찍 놓아 0.132초 일찍 성공했다. 공식 회차는 단계별 조작 기록을 확보하지 못해 실패 원인은 미확정이다. 원자료는 `~/demo_gen/robolab_dec08/droid-bottle-280-audit-UeA9O1/analysis.json`이다.

**10:30 실제 조작 비교 결과.** 사전에 고정한 새 배치에서 모델별 2회씩, 총 4회 모두 종료 점수를 받았다. 두 모델 모두 바나나를 그릇에 넣은 횟수는 0/2, 전체 과제 성공도 0/2였다. 배치 382591667에서는 둘 다 바나나와 접촉하지 못했다. 144031582에서는 후속 모델이 30.50초에, 기존 모델이 40.83초에 처음 접촉했다. 두 모델 모두 해당 접촉 시점에 채점기의 파지 신호가 잠시 켜졌다. 바나나의 최대 상승은 각각 0.93mm·2.36mm였고 어느 쪽도 투입 단계에 도달하지 못했다. 두 모델의 배치별 초기 물리 상태 값 차이는 0이었다. 배치 간 바나나 초기 위치는 3.55cm 달랐고 모든 회차에서 추론 오류는 0건이었다.

이번 두 배치에서는 일시 파지가 관측된 배치 수는 두 모델이 같았고, 추가 학습 후에도 투입 성공과 최종 점수는 오르지 않았다. 새 체크포인트는 연구용으로 보존하고 노란 블록 C2를 제출 1순위로 유지한다. Alpamayo 학습과 채점은 모두 로컬에서 수행했으며 대회 크레딧 사용과 공식 접수는 각각 0이다. 원점수와 초기 자세 검증은 `~/demo_gen/robolab_dec08/alpamayo-banana-eval-c_i_yiw0/summary.json`, 학습 지표·재현 절차는 `~/demo_gen/robolab_dec08/alpamayo-banana-train-bbhvgB/RESULT.md`에 있다.

### 12월 8일 11시 · C2 노란 블록 후보 제출 판단

첫 공식 제출을 보류했다. 새 RoboLab 표준 배치에서 팀 최고 대비 쌓기는 0→1점, 겨자 놓기는 1→1점이었고 혼합 12세션에서는 36건 모두 15초 안에 응답했다. 두 lab 부문의 로컬 장면·과제 파일이 없어 네 부문 가중 성적이 팀 최고 43.33%를 넘는다는 근거는 아직 없다. 후보의 로컬 이미지에는 제출용 레지스트리 digest가 연결되지 않았다. 09시 이후 공식 목록을 조회한 결과 접수는 0회로 3회 남았다. [오늘 액션플랜](superpowers/plans/2026-12-08-daily-actions.md)

### 12월 8일 11:06 · C2 노란 블록 후보 공식 접수

사용자가 제출을 승인한 뒤 서울 11:06:08에 C2 노란 블록 후보를 공식 Stage 2에 1회 접수했다. 제출 ID는 `139fa4251f808cd2`이며 11:06 조회에서 `running`이었다. 오늘 09시부터 공식 1회 사용, 2회 남았다. [공식 제출 기록](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=139fa4251f808cd2)

제출 이미지 `docker.io/robertchoi0631/molmoact2-droid-steps5@sha256:8556946ffc6cafdb7bfe10e1d5c8950b57c0f93be998ae3a4a45542d1242d527`의 원격 매니페스트가 가리킨 config ID는 `sha256:3ad4db9931cb4d029487630dd5ef118cc94bd2416662b3580dcab5bf19aa45b6`로, 실험에 사용한 로컬 이미지와 일치한다. 원본 영수증과 해시 검증은 팀 서버의 `~/demo_gen/robolab_dec08/c2-yellow-official/`에 있다.

#### 팀 최고 모델과의 비교 및 제출 근거

비교 기준은 공식 종합 **43.33%**를 기록한 팀 최고 모델(`7779620e87e38fda`)이다. 이번 후보는 공식 종합 **42.50%**였던 C2(`3329f01e6ad6b564`)의 가중치와 기존 바나나 지시 분기를 유지하면서, 노란 블록을 빨간 블록 위에 쌓으라는 지시에는 π0.5를 호출한다. 이전 공식 RoboLab 표준 평가에서 이 과제는 팀 최고와 기존 C2 모두 각각 1회 시도해 0점이었다. [팀 최고 공식 성적](stage2-7779620e87e38fda.md) · [기존 C2 공식 성적](#c2-공식-최종-결과) · [후보의 지시 분기 설정](../docker/skill-route/README.md)

| 로컬 과제 | 배치 또는 장면 | 팀 최고 | 제출 후보 |
|---|---:|---:|---:|
| 노란 블록을 빨간 블록 위에 쌓기 | 713914 | 0 | 1 |
| 같은 쌓기 과제 · 사전에 고정한 새 배치 | 889884206 | 0 | 1 |
| 겨자를 왼쪽 통에 놓기 | 713913 | 1 | 1 |
| 같은 겨자 과제 · 사전에 고정한 새 배치 | 893133375 | 1 | 1 |
| MolmoSpaces 주전자 집기 | 287 | 1 | 1 |

쌓기 성공은 **두 배치 모두 팀 최고 0점, 후보 1점**이었다. 겨자 두 배치와 주전자 한 장면에서는 기존 성공을 유지했다. 모델 간 최초 물체·관절 상태를 대조했고, 주전자 장면은 같은 초기 상태에서 보관한 팀 최고 실행과 후보의 새 실행을 비교했다. 첫 카메라 영상에는 렌더링 차이가 있었다. [12월 7일 장면별 기록](#노란-블록-후보와-팀-최고-모델의-로컬-비교) · [12월 8일 미사용 배치 비교](#12월-8일-오전--노란-블록-후보와-교정-데이터-점검)

**제출을 결정한 이유.** 같은 이미지·같은 배치 713914에서 노란 블록 분기만 끄면 0점, 켜면 1점이었다. 이 대조로 해당 배치에서 분기 효과를 분리했고, 새 배치 889884206에서도 팀 최고 대비 이득이 반복됐다. 제출에 사용한 이미지로 A5000 24GB 한 장에서 혼합 12세션을 실행했을 때 36건 모두 유효한 행동을 반환했다. 최장 응답은 13.04초로 요청 제한 15초 안이었다. 이 결과를 근거로 사용자 승인 후 공식 제출 1회를 사용했다.

**공식 채점에서 확인할 점.** 두 lab 부문의 장면·과제 파일이 없어 로컬에서 네 부문 종합 점수는 측정하지 못했다. 기존 C2의 공식 210회 중 쌓기 한 회만 0→1점으로 바뀐다고 가정하면 종합 기여는 약 0.48%p, 환산 점수는 약 42.97%다. 팀 최고 43.33%를 넘으려면 다른 회차에서도 순점수가 더 필요하다. 11:07 서울 기준 이번 제출은 공식 채점 중(`running/evaluating`)이었다. 최종 결과에서 쌓기 과제의 개선과 MolmoSpaces·RoboLab 표준 및 lab 부문의 점수 변화를 팀 최고와 비교한다. [이번 공식 제출](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=139fa4251f808cd2)

### 12월 8일 알파마요 실패 배치에서 C2와 비교

11:28 서울 시각에 알파마요가 실패한 두 배치에서 기존 C2의 바나나 우선 π0.5 경로를 로컬로 실행했다. 각 배치에서 시작 시점의 로봇·그리퍼와 세 물체 자세는 알파마요 평가와 일치했다. 카메라 설정, 15Hz 명령 주기, 시간 제한, 추론 시간 반영 조건도 같았다. 첫 렌더링 영상의 평균 절대 픽셀 차이는 카메라별 1.60~2.30/255였다. C2는 두 배치에서 모두 바나나와 큐브 투입까지 완료했고, 기존·후속 알파마요는 같은 두 배치에서 각각 0점이었다. [알파마요 학습 및 최초 평가](#12월-8일--alpamayo-바나나-투입-구간-후속-학습)

| 초기 배치 | C2 바나나 파지 → 그릇 투입 | C2 큐브 투입 | 후속 알파마요에서 관측한 동작 |
|---|---|---:|---|
| 382591667 | 12.70초 → 17.30초 | 30.37초 | 접촉 0회. 처음 닫기 목표를 발행했을 때 손 기준점과 바나나 기준점의 거리는 200.5mm였다. 같은 기준으로 C2는 42.7mm였다. |
| 144031582 | 16.50초 → 21.30초 | 33.30초 | 30.50초에 접촉했고 전체 접촉 표본은 5개였다. 최대 상승은 0.93mm, C2는 11.94cm였다. |

닫기 시점은 발행한 그리퍼 목표가 처음 0.5 이상이 된 때다. 거리는 같은 시뮬레이션 시각에 기록된 그리퍼 기준점과 바나나 물체 좌표 원점 사이 거리다. 첫 배치의 손목 영상에서 알파마요는 닫기 목표 발행 시 바나나가 손가락 앞쪽에 있었고, C2는 손가락 사이에 둔 상태였다. 두 번째 배치는 접근 뒤 파지를 유지하는 동작이 교정 대상이다. 두 배치의 기록을 진단용으로 보존하고, 교정 시연 수집과 최종 평가는 서로 다른 새 배치를 사용한다.

팀 서버 원자료는 `~/demo_gen/robolab_dec08/c2-alpamayo-pair-b4AJsn/summary.json`과 `alpamayo-grasp-audit-icYQV2/`의 시점별 손목 영상·거리표에 있다. 공식 제출과 크레딧 사용은 각각 0회·0크레딧이었다.

### 12월 8일 알파마요 교정 시연과 후속 모델 비교

C2 대조에 사용한 배치와 겹치지 않는 두 학습 배치에서 후속 알파마요를 먼저 실행하고, 실패가 관측된 시점에 시뮬레이터의 물체 자세를 사용하는 전문가 제어기로 전환했다. 185309129에서는 바나나에 닿지 않은 상태에서 그리퍼를 닫았고, 185309497에서는 430번째 제어 시점까지 접촉에 실패해 손과 바나나가 수평으로 약 14cm 떨어져 있었다. 전문가가 재정렬해 두 배치 모두 바나나 투입으로 0.5점을 얻었다. 그 뒤의 큐브 과제는 이 데이터 수집 범위에서 제외했다. 파지했던 물체를 놓친 뒤 회복하는 유형은 이 두 시연에 없다.

영상을 세 카메라의 제어 시점과 대조하고, 역기구학을 거친 7개 관절 목표와 그리퍼 명령을 확인했다. 교정 구간은 두 배치 각각 관측 205개·252개로 합계 457개다. 후속 실험용으로는 겹치는 제어 명령을 제거한 뒤 배치별 27개·32개 관측을 골랐다. 일반 성공과 교정 조건에 각각 **59개 관측·서로 다른 실제 명령 217개**를 추가한다. 두 조건은 같은 12월 8일 체크포인트와 공통 관측 876개에서 출발한다. 일반 성공 자료는 기존 학습 배치의 미사용 명령이고 교정 자료는 새 배치에서 수집했으므로, 결과 비교에는 배치와 수집 방식의 차이도 포함된다.

평가용 배치 361845907·792166451·624738217은 학습 전에 별도로 고정했다. 각 배치에서 기존 모델, 일반 성공 추가 모델, 교정 추가 모델의 실제 접촉·파지 유지·운반·투입 및 최종 점수를 비교한다. 시뮬레이터의 물체 자세·접촉 신호는 교정 시연 생성과 평가에 쓰고, 학습된 정책은 카메라 및 로봇 상태를 입력받는다. 원자료는 팀 서버 `~/demo_gen/robolab_dec08/alpamayo-live-corrections-NKHgrE/train-audit.json`, 비교 명세와 표본 대응표는 `alpamayo-matched-correction-NM0FaL/preregister.json`과 `matching.json`에 보존했다.

11:35에 두 모델의 행동 출력층 학습을 마쳤다. 각각 관측 935개와 유효 명령 3,371개를 사용해 14에폭, 280회씩 같은 순서로 파라미터를 갱신했다. 추가한 실제 명령 217개 중 그리퍼 닫기 목표는 일반 시연 15개, 교정 시연 149개였다. 같은 검증 시연에서 그리퍼 평균절대오차는 기존 0.14332, 일반 0.14082, 교정 0.14128이었다. 개폐 전환 정확도는 각각 63.51%, 62.16%, 61.49%였다. 새 두 모델과 기존 모델을 각각 같은 배치에서 비교하는 로컬 시뮬레이션 9회를 시작했다.

**별도 파지 상실 시연.** 세 모델의 가중치를 확정한 뒤 학습용 예비 배치 185309823에서 알파마요의 일시 파지와 접촉 상실을 관찰했다. 파지 판정 후 마지막 연속 접촉은 10프레임이었고, 2cm 이상 들어 올리기 전에 접촉이 끊겼다. 5프레임 연속 비접촉 뒤 236번째 프레임에서 전문가가 제어를 이어받아 다시 잡았다. 315번째 프레임에 2.5cm 들어 올린 상태를 유지했고, 341번째 프레임에 3cm 운반, 433번째 프레임에 바나나 투입으로 0.5점을 얻었다. 검증한 전문가 명령 197개는 다음 학습용으로 별도 보존했다. 이번 일반·교정 모델의 가중치에는 반영되지 않았다. 세부 기록은 팀 서버 `~/demo_gen/robolab_dec08/alpamayo-loss-only-reserve-DXvR0u/reserve-outcome.json`에 있다.

**11:54 독립 평가 완료.** 세 모델을 배치마다 한 번씩 실행해 총 9회의 공식 형식 로컬 점수를 수집했다. 같은 배치에서 세 모델의 초기 로봇·물체 상태 29개 값은 모두 일치했다. 파지 유지는 접촉한 상태로 시작 높이보다 2cm 이상 들어 올려 0.20초 이상 유지한 경우, 운반은 그 상태에서 첫 안정 파지 위치로부터 수평으로 2cm 이상 이동한 경우로 사전에 정의했다.

| 독립 배치 3개에서 확인한 항목 | 기존 알파마요 | 일반 성공 시연 추가 | 교정 시연 추가 |
|---|---:|---:|---:|
| 바나나 접촉 및 채점기 파지 신호가 관측된 배치 | 2/3 | 2/3 | 2/3 |
| 2cm 이상 들어 파지를 유지한 배치 | 0/3 | 1/3 | 0/3 |
| 들어 올린 뒤 수평 운반한 배치 | 0/3 | 1/3 | 0/3 |
| 그릇에 바나나 투입 / 전체 과제 성공 | 0/3 · 0/3 | 0/3 · 0/3 | 0/3 · 0/3 |

624738217에서 일반 모델은 26.83초에 파지를 유지하고 27.10초에 운반 조건을 충족했다. 이 회차 최대 상승은 7.80cm였다. 같은 배치에서 교정 모델은 23.03초에 접촉했지만 최대 상승은 1.51mm였고, 기존 모델은 접촉하지 못했다. 다른 배치 361845907에서 교정 모델의 최대 상승은 11.83mm였다. 두 교정 시연에서 전문가가 바나나를 넣었어도 학습한 정책은 독립 배치에서 그 동작을 재현하지 못했다. 세 새 배치에서 과제 점수 개선이 관측되지 않아 교정 모델은 연구용으로 보존한다.

9회 모두 시뮬레이션 60초를 완료했다. 추론 1,386건 중 오류와 15초 초과는 0건, 최장 왕복은 0.335초였다. 한 회차가 다른 작업의 이미지 로딩과 겹쳤고, 그 회차도 60초를 완료했으며 최장 응답은 0.256초였다. 체크포인트와 오프라인 지표는 별도 CPU 재학습에서 파일 단위로 일치했다. 이번 알파마요 학습·평가는 모두 로컬에서 실행해 대회 크레딧 사용은 0이다. 원점수와 검증은 `alpamayo-matched-correction-NM0FaL/summary.json` 및 `refit-verification.json`에 있다.

### 12월 8일 Droid Mini 국자 집기 592

알파마요 평가와 병렬로 팀 최고가 공식 1점, 후보 B가 0점을 받은 국자 집기 장면을 재현했다. 첫 로컬 시도는 두 모델 모두 집 63 장면 파일이 없어 정책 호출 전 초기화에서 중단됐다. 공개 장면 패키지 111,135바이트를 받아 73개 파일을 확인하고 설치했다. 1,557개 파일 참조를 검산하고 시뮬레이터 컴파일·초기화를 확인한 뒤 같은 장면을 다시 채점했다.

로컬에서는 팀 최고와 B 모두 1점이었다. 두 모델의 시작 상태 값 3,248개와 세 카메라의 첫 디코딩 영상이 일치했다. B는 5.974초, 팀 최고는 6.040초에 처음 접촉했고, 두 모델 모두 8.218초에 국자를 잡아 9.208초에 성공했다. 이번 장면에서는 공식 B의 감점을 재현하지 못했다. 팀 서버의 `~/demo_gen/robolab_dec08/droid-ladle-592-caYm4A/audit.json`에 최초 미채점 사유를, `droid-ladle-592-resume-25zCp6/summary.json`에 재실행 결과를 보존했다.

### 12월 8일 C2 노란 블록 후보 공식 최종 결과

제출 `139fa4251f808cd2`은 13:21:31 KST에 마지막 부문까지 210회 채점을 마쳤다. 노란 블록을 빨간 블록 위에 쌓는 `StackYellowOnRedTask`는 공식 1회에서 완전 성공해 1점을 받았다. 기존 C2와 팀 최고는 같은 이름의 과제에서 각각 0점이었다. 네 부문을 회차 수로 가중한 종합은 **41.86%**로 기존 C2보다 0.63%p, 팀 최고보다 1.47%p 낮았다. 차이는 반올림 전 원점수로 계산했다. [이번 공식 리플레이](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=139fa4251f808cd2) · [기존 C2](#c2-공식-최종-결과) · [팀 최고](stage2-7779620e87e38fda.md)

**14:47 KST 공식 재확인.** 평가 서버에서 네 부문이 모두 `finished`이고 남은 회차가 0개임을 확인했다. 210점 만점의 합계는 노란 블록 후보 **87.9133점**, 기존 C2 **89.2467점**, 팀 최고 **90.9967점**이었다. 노란 블록 후보의 종합은 87.9133 ÷ 210 × 100 = **41.86%**다. [후보 공식 결과](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=139fa4251f808cd2) · [기존 C2 공식 결과](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=3329f01e6ad6b564) · [팀 최고 공식 결과](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=7779620e87e38fda)

| 공식 부문 | 회차 | 노란 블록 후보 | 기존 C2 | 팀 최고 |
|---|---:|---:|---:|---:|
| MolmoSpaces 표준 | 50 | 40.00% | 38.00% | 42.00% |
| MolmoSpaces lab | 55 | 52.73% | 56.36% | 60.00% |
| RoboLab 표준 | 50 | 31.83% | 32.49% | 23.99% |
| RoboLab lab | 55 | 41.82% | 41.82% | 45.45% |
| **종합** | **210** | **41.86%** | **42.50%** | **43.33%** |

기존 C2와 비교해 MolmoSpaces 표준은 19→20회 성공, lab은 31→29회 성공이었다. RoboLab lab은 둘 다 23/55회 성공했다. RoboLab 표준은 둘 다 9/50회 완전 성공했지만 완전 성공과 부분점수를 합산한 결과는 16.25점에서 15.91점으로 줄었다. 같은 과제명으로 맞춘 50회 중 7개에서 점수가 올랐고 7개에서 내렸으며 36개는 동점이었다. 노란 블록 쌓기, 그릇을 통에 넣기, 장난감을 통에 넣기에서 각각 1점을 더 얻었다. 반면 `RubiksCubeTask`, `RubiksCubeThenBananaTask`, `WoodSpatulaToBowlTask`에서 각각 1점, 바나나 먼저 넣기에서 0.5점을 잃었다.

전체에서는 목표 과제 1회의 이득이 +1점, 나머지 209회의 순변화가 −2⅓점이었다. 후보는 두 로컬 배치와 이번 공식 회차에서 노란 블록 쌓기에 성공했고, 나머지 과제의 변동 원인은 이번 제출 간 점수 비교로 확인되지 않았다. 팀 서버의 `~/demo_gen/robolab_dec08/c2-yellow-official/`에 부문별 점수·완료 회차(`final-scores.json`)와 210개 과제별 성공·부분점수(`139fa4251f808cd2-per-task.json`)를 저장했다.

#### 기존 C2와 팀 최고에서 달라진 과제

세 제출에서 부문과 과제 식별자가 일치하는 210개를 대조했다. 표의 상승·하락·동점은 과제 수이며, 순증감은 회차별 점수 차이의 합이다. RoboLab 표준은 1점 미만의 부분점수까지 포함한다. 같은 과제라도 공식 실행의 초기 배치와 카메라 순서가 일치했는지는 확인되지 않았다.

| 부문 | 기존 C2 대비 상승 / 하락 / 동점 | 순증감(점) | 팀 최고 대비 상승 / 하락 / 동점 | 순증감(점) |
|---|---:|---:|---:|---:|
| MolmoSpaces 표준 | 3 / 2 / 45 | +1.00 | 1 / 2 / 47 | −1.00 |
| MolmoSpaces lab | 2 / 4 / 49 | −2.00 | 2 / 6 / 47 | −4.00 |
| RoboLab 표준 | 7 / 7 / 36 | −0.33 | 8 / 5 / 37 | +3.92 |
| RoboLab lab | 4 / 4 / 47 | 0.00 | 4 / 6 / 45 | −2.00 |
| **전체** | **16 / 17 / 177** | **−1.33** | **15 / 19 / 176** | **−3.08** |

팀 최고 대비 RoboLab 표준에서 얻은 3.92점보다 두 lab에서 잃은 6점이 컸다. 기존 C2 대비 RoboLab lab은 23/55로 같아도 성공한 과제 4개가 바뀌었다. 서랍 닫기와 위쪽 서랍 닫기는 기존 C2·팀 최고가 모두 성공했고 이번에는 실패했다. 반대로 펜을 오른쪽으로 옮기기와 펜을 꺼낸 뒤 컵을 옮기기는 세 후보 중 이번 후보만 성공했다. 두 서랍 닫기를 다음 후보의 대조 과제로 두고, 실제 관측과 행동 로그에서 처음 달라진 동작을 확인한다.

#### 상위권에서 더 자주 성공한 과제

13:22 KST 공개 종합 보드에서 OPG의 최고 제출은 43.33%로 순위가 매겨진 61개 팀 중 26위였다. 공개 기준 모델 4종은 순위 집계에서 제외된다. 당시 10위 Joki(57.32%)와 1위 syouya_tobita(69.44%)까지의 차이는 210회 점수 합계로 각각 29.38점과 54.83점이었다. [공식 종합 보드](https://platform.positronic.ro/v1/leaderboards.get?leaderboard=competition.sim_stage_2_v5)

공개 리플레이에서 MolmoSpaces 표준의 `FrankaPickHardBench`·`FrankaPickandPlaceHardBench`(각 9회) 성공은 OPG 2/18회(1+1), Joki 15/18회(7+8), syouya_tobita 14/18회(8+6)였다. Joki가 이 부문 50회에서 OPG보다 더 성공한 17회 중 13회가 이 두 과제군에서 나왔다. RoboLab 표준의 완전 성공은 같은 순서로 5/50회, 20/50회, 25/50회였다. 리플레이의 지시문으로 묶으면 통에 물체를 넣는 17회에서 세 팀은 각각 1·5·9회 완주했다. 큐브·바나나를 그릇에 넣는 4회에서는 각각 0·3·3회 완주했다. [OPG 리플레이](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=7779620e87e38fda) · [Joki 리플레이](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=4e0e75dea007a3d4) · [syouya_tobita 리플레이](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=974724b23807164)

#### 개선 방법과 검증 우선순위

1. **RoboLab은 팀 최고 이미지에 통에 넣기 동작부터 한 가지씩 적용한다.** 먼저 여러 큐브·블록을 통에 담는 과제에서 팀 최고 정책과 π0.5를 비교한다. 공식 표준의 과제 점수는 팀 최고와 같은 이미지의 재평가가 각각 ⅓, π0.5 단독이 0.875, FLUX 단독이 ⅙이었다. 한 지시의 과거 공식 점수로 정책을 결정하면 초기 배치 차이를 학습 효과로 오인할 수 있다. 첫 비교는 종이팩 분리수거, 큐브·블록 통에 넣기, 큐브 또는 바나나를 그릇에 넣기 3과제로 정한다. 팀 최고는 같은 이미지의 두 공식 실행에서 과제별로 0·⅓·0점, π0.5 단독은 1·0.875·1점이었다. 과제당 독립 배치 2개를 고정하고, 같은 배치·카메라 순서에서 두 정책을 교대로 실행한다(3×2×2 = 12회). 물체별 투입 수, 완전 성공률, 부분점수 합계를 비교하고 우세한 과제군은 다른 집·배치에서 다시 확인한다. 그릇을 통에 넣는 과제도 함께 확인한다. 평가 전용 배치 713901에서는 두 정책 모두 그릇을 잡은 뒤 투입에 실패했으므로, 별도 학습 배치에서는 파지 직후부터 통까지 운반하고 손을 펴는 구간의 시연을 수집한다. [세 정책의 공식 비교](stage2-7e7142d867c3664c.md) · [동일 배치의 로컬 대조 결과](#12월-7일-저녁--팀-최고와-π05의-동일-배치-비교)
2. **MolmoSpaces는 어려운 집기와 놓기를 따로 진단한다.** 두 과제군에서 팀 최고는 집기 1/9·놓기 1/9, 기존 C2와 이번 후보는 각각 1/9·0/9였다. 실제 지시문에 당시 팀 최고 코드를 적용하면 어려운 집기 9회 중 7회는 MolmoAct2, 놓기 9회는 모두 MolmoBot을 선택한다. 이는 코드로 복원한 선택이며 공식 서버에서 실제로 호출된 정책은 미확인이다. 두 유형별로 미사용 집에서 12장면씩 고정한 뒤, 팀 최고가 선택한 정책과 반대쪽 정책에 같은 지시·배치·카메라를 준다. 장면 초기화와 실제 정책 선택을 기록하고, 접촉, 3cm 들어 올리기, 운반, 손을 뗀 뒤 안착 중 처음 실패한 단계를 기록한다. 단순 집기는 접촉을 유지하며 물체를 3cm 이상 든 상태가 1초 지속되는지, 놓기는 손을 뗀 뒤 공식 안착 조건이 1초 유지되는지를 따로 채점한다. 과거 집기 시연 186개에 교정 시연 6개를 더한 실험에서는 독립 20장면 성공이 양쪽 모두 1회였다. 다음 학습에서는 반복해서 실패한 단계의 교정 시연을 모으고, 같은 데이터 양과 학습 횟수로 일반 성공 시연만 사용한 모델과 비교한다. [기존 교정 실험](#로컬-평가-결과) · [공식 성공 조건](https://competition.phail.ai/rules#success)
3. **통합 후보는 얻은 점수와 잃은 점수를 함께 계산한다.** 팀 최고에서 노란 블록 1회만 0→1이고 나머지 209회가 같다고 가정하면 종합은 43.81%다. 같은 팀 최고 이미지의 과거 공식 성적은 43.33%와 41.78%였다. 한 번의 공식 결과로 0.48%p 규모의 효과를 가려내기 어렵다. 먼저 팀 최고 원본, 전문가 모델을 적재하고 호출을 끈 이미지, 목표 지시에서만 전문가를 호출하는 이미지를 동일 조건에서 비교한다. 대상 과제군은 미사용 배치에서 반복하고, 기존 성공 과제인 서랍 닫기·겨자 투입·Droid Mini 집기도 함께 재검증한다. 공식 비중 50·55·50·55에 따른 종합 추정은 네 부문을 모두 측정한 뒤 제시한다. 현재 로컬 lab 장면·과제가 부족해 표준 부문만으로는 판정할 수 없다. [같은 이미지의 재평가](stage2-2792eb942c50c57c.md) · [로컬 검증 여건](superpowers/plans/2026-12-08-daily-actions.md)

월드모델은 두 정책이 제안한 행동 중 어느 쪽이 실제 투입에 성공할지 고르는 용도로 먼저 검토한다. 선택 결과를 팀 최고 또는 π0.5 하나를 계속 쓰는 경우와 같은 미사용 배치에서 비교해, 최종 투입 성공이 더 늘어나는지 측정한다. 알파마요는 이번 독립 3배치에서 일반 시연 추가 모델만 한 번 들어 나르는 데 성공했고 세 모델 모두 투입 0/3이었다. 운반에 성공한 배치에서는 방출·안착, 나머지 배치에서는 파지 유지부터 점검한다. 독립 배치에서 투입 점수가 오를 때 제출 후보로 재검토한다. [알파마요 독립 평가](#12월-8일-알파마요-교정-시연과-후속-모델-비교)

#### 종이팩 투입에서 공식 결과와 로컬 실행 비교

RoboLab 표준의 종이팩 분리수거(`RecycleCartonTask`)에서 팀 최고, 기존 C2, 이번 노란 블록 후보는 공식 평가에서 각각 0점을 받았다. π0.5 단독은 같은 과제의 공식 회차에서 1점이었다. 각 제출당 한 회차의 기록이다. [π0.5 단독 공식 결과](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=c8c6e43fb08cd62) · [공식 제출별 비교표](#12월-8일-c2-노란-블록-후보-공식-최종-결과)

오늘 로컬에서는 새 배치 `840208182`에 팀 최고와 π0.5 단독을 차례로 실행했다. 우유팩과 주스팩 2개를 회색 통 안에 놓는 과제다. 첫 명령 전 시뮬레이션 0.100초에 기록된 관절·그리퍼와 물체 8개의 자세 값은 두 실행에서 모두 일치했다. 세 카메라의 순서와 첫 프레임 시각도 같았다. 시뮬레이터의 물체별 파지 신호와 그리퍼에서 분리된 뒤의 통 안착 신호로 각각 집은 수와 투입 수를 셌다.

| 로컬 정책 | 집은 종이팩 | 통에 넣은 종이팩 | 최종 점수 |
|---|---:|---:|---:|
| 팀 최고 | 1/2 | 0/2 | 0 |
| π0.5 단독 | 2/2 | 2/2 | 1 |

이 배치에서 팀 최고는 우유팩을 잡았으나 통에 넣지 못했고 주스팩은 잡지 못했다. π0.5는 두 팩을 모두 넣었다. 이로써 한 로컬 배치에서 공식 점수 차이의 방향을 재현했다. 공식 실패 회차에서 같은 동작이 원인이었는지는 확인되지 않았다. 14:47 KST 기준 로컬 비교는 12회 중 2회 채점 완료였다. 두 번째 종이팩 배치에서 모델 순서를 뒤집어 투입 성공이 반복되는지 확인한다. 로컬 회차별 점수와 물체 신호는 팀 서버의 `~/demo_gen/robolab_dec08/pi05-bin-bowl-pairs-hhpsdo0v/progress.json`에 보존한다.

#### RoboLab 투입 3과제 로컬 비교 완료

15:43 KST에 12회 모두 채점했다. 3과제에 새 배치 2개씩을 적용했고, 두 정책의 초기 물리 상태를 대조한 6쌍 모두 비교에 포함했다. 아래 점수는 각 배치에서 **팀 최고 → π0.5 단독** 순서로 표시한 평가기 최종값이다.

| 과제 | 첫 배치 | 두 번째 배치 |
|---|---:|---:|
| 종이팩 분리수거 | 0 → 1 | 0 → 0 |
| 큐브·블록 통에 넣기 | 0.5 → 0.5 | 0.5 → 1 |
| 큐브 또는 바나나를 그릇에 넣기 | 1 → 1 | 0 → 1 |

6점 만점의 점수 합계는 팀 최고 2.0점, π0.5 4.5점이었다. π0.5가 3쌍에서 앞섰고 3쌍은 동점이었다. 각 과제에서 우위가 나온 배치는 두 개 중 하나이므로, 공식 후보에 적용하기 전에 추가 미사용 배치에서 같은 이득이 반복되는지 확인한다. 서버 원본은 `~/demo_gen/robolab_dec08/pi05-bin-bowl-pairs-hhpsdo0v/pair-results.csv`와 `outcome-counts.json`에 보존했다.

### 12월 8일 투입 3과제 개선 후보

팀 최고 제출 `7779620e87e38fda`(43.33%)의 MolmoBot·5스텝 MolmoAct2 선택 규칙을 유지하고, 종이팩 분리수거·큐브와 블록을 통에 넣기·큐브 또는 바나나를 그릇에 넣기의 기본 지시 3개에서만 π0.5를 선택하도록 이미지를 만들었다. C2에 상주하는 세 정책의 실행 환경을 재사용했다. 기존 바나나 먼저·노란 블록 쌓기 지시는 팀 최고 분기로 보낸다. 기존 최고 이미지와 추가 워커의 상주·교체 비용, 독립 실행과 통합 π0.5의 입력 처리와 시간 차이는 실측 대상이다.

팀 최고 제출의 공개 리플레이에서 210개 지시를 대조했다. 새 선택기는 RoboLab 표준 3/50개를 π0.5로 보내고, MolmoSpaces 표준 0/50·MolmoSpaces lab 0/55·RoboLab lab 0/55개를 π0.5로 보냈다. 나머지 207개의 정책 선택이 같아도 최종 행동이나 점수까지 같다는 보장은 없다. 앞선 로컬 12회는 팀 최고와 π0.5 단독의 비교였고 6쌍 점수 합계는 각각 2.0점과 4.5점이었다. [팀 최고의 공식 지시문](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=7779620e87e38fda) · [로컬 점수](#robolab-투입-3과제-로컬-비교-완료)

세 과제의 공식 점수도 확인했다. 종이팩·큐브와 블록·큐브 또는 바나나 순서로 팀 최고는 각각 0·⅓·0점, π0.5 단독의 첫 제출은 0.5·0.75·1점, 재평가는 1·0.875·1점이었다. 각 기록은 과제당 한 회다. 나머지 207회의 점수가 팀 최고와 정확히 같다고 가정하면, 두 단독 기록을 각각 대입할 때 종합은 44.24%와 44.54%다. 세 과제를 모두 만점으로 올릴 때의 상한은 44.60%(팀 최고 대비 +1.27%p)다. 이 계산에는 통합 이미지의 실측 점수가 들어가지 않았다. [팀 최고](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=7779620e87e38fda) · [π0.5 첫 제출](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=6447053d8f86c5e3) · [π0.5 재평가](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=c8c6e43fb08cd62)

Docker Hub에 올린 태그는 `docker.io/robertchoi0631/molmoact2-droid-steps5:best-three-bin-bowl-dec08-d5eba699be2b`, 매니페스트 digest는 `sha256:2d9e31fe510d3a19f17994110f551b70a372efa9d3bd57fd629786f5f16c7385`다. 원격 매니페스트의 config가 로컬 이미지 `sha256:d5eba699be2bc0b257048d2cd02ea6ad7eb8ae5db3ed75dc00704387e047ed60`와 일치했다. 레이어 압축 합계는 40.34 GB다. 16:08 KST에 이 이미지로 A5000 24 GB 혼합 부하 검증을 마쳤다. 12세션에 3회씩 보낸 36건 모두 유효한 행동을 반환했고 정책 선택 오류와 15초 초과는 각각 0건이었다. 최장 응답은 8.53초, GPU 메모리 사용량의 관측 최댓값은 21,224 MiB였다. 예열·단독 요청 12건도 모두 유효했다. 종이팩·큐브와 블록·큐브 또는 바나나의 새 배치에서 통합 이미지의 실제 과제 점수를 별도로 측정 중이다. 16:08 당시 공식 1회 접수는 사용자 승인 대기 중이었다. 실행 기록은 팀 서버 `~/demo_gen/robolab_dec08/best-three-official-w02etnpj/`와 `best-three-behavior-6mk7sk1v/`에 있다.

16:20 KST에 통합 이미지의 첫 미사용 배치 쌍을 채점했다. ‘큐브 또는 바나나를 그릇에 넣기’의 배치 `1900827772`에서 팀 최고는 물체 하나를 잡았지만 그릇에 넣지 못해 0점, 후보는 하나를 그릇에 놓아 1점이었다. 초기 물리 상태 6개 기록과 카메라 순서·시각이 같았다. 두 실행의 첫 RGB 이미지는 픽셀 단위로 일치하지 않았다. 후보의 실제 정책은 π0.5였고 응답 10건 중 최장은 4.94초였다.

16:58 KST에 통합 이미지의 독립 검증 8회를 마쳤다. 목표 과제마다 새 배치 한 곳에서 팀 최고와 후보를 각각 실행했다. 큐브 또는 바나나를 그릇에 넣기, 종이팩 분리수거, 큐브·블록을 통에 넣기에서 각각 팀 최고 0점·후보 1점이었다. 마지막 배치 `1250243692`에서 통 안에 놓은 물체는 팀 최고 1/7개, 후보 7/7개였다. 기존에 팀 최고가 성공한 겨자 투입과 주전자 집기도 보존된 동일 배치에 후보를 실행해 각각 1점을 확인했다. 주전자 첫 실행은 측정 모듈 누락으로 모델 호출 전에 종료돼 동일 조건으로 재실행했다. 두 lab 부문에서 이 이미지의 점수는 미측정이다. 16:59에 GPU를 MolmoSpaces 비교 실험에 인계했다. 배치별 원본은 팀 서버 `~/demo_gen/robolab_dec08/best-three-behavior-6mk7sk1v/pair-results.csv`에 보존했다.

### 12월 8일 MolmoSpaces Hard 집기·놓기 9쌍 비교

17:14 KST에 로컬에서 실행 가능한 9장면의 18회를 모두 채점했다. 9쌍의 초기 물리 상태와 카메라 시각이 일치했다. 집기 4쌍은 두 실행 모두 MolmoBot을 호출했고 각각 2/4점이었다. 놓기 5쌍은 팀 최고 경로인 MolmoBot이 4/5점, 대체 MolmoAct2가 0/5점이었다. 포크·비누병·꽃병·컵은 MolmoBot만 성공했고, 감자는 양쪽 모두 실패했다. 이 다섯 장면의 결과는 기존 놓기 경로 유지를 지지한다. 추가 15장면은 배경 물체 파일 확보가 필요하다. 17:14:46에 GPU 두 장을 반환했다. 장면별 점수와 진단은 팀 서버 `~/demo_gen/robolab_dec08/molmo-hard-paired-TpRFHD/pairs.csv`와 `comparison.json`에 보존했다.

### 12월 8일 17:25 · 투입 3과제 후보 공식 접수

사용자가 투입 3과제 후보의 공식 1회를 승인해 17:25 KST에 `competition.sim_stage_2_v5`로 접수했다. 제출 ID는 `35081310145b249`, 접수 직후 상태는 `pending`이다. 공식 접수에서 확인한 digest `sha256:2d9e31fe510d3a19f17994110f551b70a372efa9d3bd57fd629786f5f16c7385`는 독립 검증을 마친 이미지와 일치했다. 오늘 09시 이후 공식 접수는 2회이며 1회가 남았다. [공식 제출](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=35081310145b249)

#### 팀 최고 모델과의 배치별 비교 및 제출 근거

비교 기준은 공식 종합 43.33%를 기록한 팀 최고 모델(`7779620e87e38fda`)이다. 제출 후보는 종이팩·큐브와 블록·큐브 또는 바나나의 기본 지시 세 개에 π0.5를 사용한다. 팀 최고 리플레이의 나머지 지시 207개에서는 기존 MolmoBot·MolmoAct2 선택 규칙을 유지한다. [팀 최고 공식 기록](stage2-7779620e87e38fda.md)

| 로컬 과제와 배치 | 팀 최고 점수 | 제출 후보 점수 | 실제 동작 |
|---|---:|---:|---|
| 종이팩을 회색 통에 넣기 · 843785023 | 0 | 1 | 팀 최고는 우유팩을 잡았지만 투입은 0/2개였다. 후보는 주스팩과 우유팩을 모두 넣었다. |
| 큐브·블록을 통에 넣기 · 1250243692 | 0 | 1 | 팀 최고는 7개 중 1개, 후보는 7개 전부를 넣었다. 표의 값은 평가기 최종 점수다. |
| 큐브 또는 바나나를 그릇에 넣기 · 1900827772 | 0 | 1 | 팀 최고는 바나나를 잡은 뒤 투입에 실패했다. 후보는 큐브를 넣었다. |
| 겨자를 왼쪽 통에 넣기 · 893133375 | 1 | 1 | 후보가 기존 MolmoAct2 경로로 투입에 성공했다. |
| 주전자 집기 · MolmoSpaces 장면 287 | 1 | 1 | 후보가 기존 MolmoBot 경로로 집기에 성공했다. |

**제출 판단.** 앞선 6개 배치에서 팀 최고와 π0.5 단독의 합계가 2.0/6점과 4.5/6점이었고, 이후 실제 제출 이미지로 새 배치를 시험해 세 목표 과제 모두에서 개선을 확인했다(0/3점 → 3/3점). 겨자·주전자는 보존된 팀 최고 성공 기록과 같은 초기 상태에서 후보를 다시 실행해 2/2점을 유지했다. 제출 이미지 자체가 A5000 24 GB에서 동시 12세션 요청 36건에 모두 지정된 정책으로 유효한 행동을 반환했고, 최장 응답은 8.53초였다. [선행 비교와 이미지 검증](#12월-8일-투입-3과제-개선-후보)

**공식 점수 해석.** 제출 이미지로 측정한 목표 과제는 과제당 한 배치이고 두 lab 부문은 로컬에서 측정하지 못했다. 같은 팀 최고 이미지도 공식 종합이 43.33%와 41.78%로 달랐다. 제출 전 예상한 약 43.6%는 이 두 기록의 평균에 π0.5의 과거 공식 세 과제 개선분 평균을 더한 시나리오다. 팀 최고 경신 여부는 이번 공식 종합으로 판단한다. [팀 최고 이미지의 재평가](stage2-2792eb942c50c57c.md) · [이번 공식 제출](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=35081310145b249)

### 12월 8일 실험에서 얻은 인사이트

1. **공식 제출은 목표 과제에서 얻은 점수와 기존 과제에서 잃은 점수를 함께 봐야 한다.** 노란 블록 쌓기는 로컬 두 배치에 이어 공식 평가에서도 성공했다. 기존 C2 대비 쌓기에서 1점을 얻었지만 나머지 209회의 합계가 2⅓점 줄어 종합은 42.50%에서 41.86%로 내려갔다. 팀 최고와 비교하면 RoboLab 표준의 이득은 3.92점, 두 lab 부문의 손실은 합계 6점이었다. 다음 후보는 기존에 성공했던 서랍 닫기 두 과제도 같은 배치에서 다시 평가한다. [공식 부문별·과제별 손익](#기존-c2와-팀-최고에서-달라진-과제)
2. **RoboLab에서는 투입을 끝까지 수행하는 세 지시에 π0.5를 적용할 근거가 있다.** 실제 제출 이미지의 새 배치에서 종이팩 투입은 0/2개에서 2/2개, 큐브·블록 투입은 1/7개에서 7/7개로 늘었다. 그릇 투입까지 세 과제의 평가 점수는 팀 최고 0/3점, 후보 3/3점이었고 겨자와 주전자의 기존 성공 2건도 유지했다. 과제당 한 배치의 결과다. 공식 210회 중 나머지 207회가 팀 최고 기록과 같고 세 목표 과제가 모두 만점일 때 종합은 44.60%다. 17:33 KST 확인 시 제출 `35081310145b249`는 네 부문 모두 채점 대기 중이었다. [로컬 비교표](#팀-최고-모델과의-배치별-비교-및-제출-근거) · [공식 제출 현황](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=35081310145b249)
3. **MolmoSpaces의 어려운 놓기에서는 기존 MolmoBot 경로를 유지한다.** 같은 초기 상태 다섯 곳에서 MolmoBot은 포크·비누병·꽃병·컵을 놓아 4/5점, MolmoAct2는 0/5점이었다. 두 실행이 모두 MolmoBot을 사용한 집기 네 장면은 각각 2/4점이었다. 다음 진단 대상은 두 모델이 모두 실패한 감자 장면이다. 접촉·들기·운반·방출 기록을 따라 각 모델이 처음 실패한 단계를 확인한다. [MolmoSpaces 9쌍 비교](#12월-8일-molmospaces-hard-집기놓기-9쌍-비교)
4. **알파마요는 배치에 따라 파지 유지와 방출을 나눠 학습해야 한다.** 독립 배치 세 곳에서 기존·일반 시연·교정 시연 모델은 각각 바나나에 2/3회 접촉했고, 투입은 모두 0/3회였다. 일반 시연 모델만 한 배치에서 바나나를 7.8cm 들어 운반했다. 그 배치는 그릇 위에서 손을 펴고 물체가 안착하는 구간을, 나머지는 접촉 뒤 파지를 유지하는 구간을 우선 검토한다. [단계별 행동과 점수](#12월-8일-알파마요-교정-시연과-후속-모델-비교)

#### 공식 사이트에서 확인한 상위권 격차

17:34 KST 공식 종합 보드를 다시 조회했다. 기준 모델을 제외한 61팀 중 OPG는 26위(43.33%), 1위는 syouya_tobita(69.44%)였다. 13:22에 10위였던 Joki는 같은 점수(57.32%)로 11위가 됐고, LSD가 58.08%로 10위에 올랐다. OPG와 현재 10위의 격차는 약 14.7%p, 210회 기준 합계 약 31점이다. [공식 종합 보드](https://platform.positronic.ro/v1/leaderboards.get?leaderboard=competition.sim_stage_2_v5)

| 팀과 순위 | RoboLab 표준 완주 (50회) | 통에 넣기 완주 (17회) | 큐브·바나나 그릇 투입 완주 (4회) | MolmoSpaces 어려운 집기·놓기 성공 (18회) |
|---|---:|---:|---:|---:|
| OPG · 26위 | 5 | 1 | 0 | 2 |
| LSD · 10위 | 20 | 4 | 3 | 9 |
| Joki · 11위 | 20 | 5 | 3 | 15 |
| syouya_tobita · 1위 | 25 | 9 | 3 | 14 |

RoboLab의 통·그릇 과제는 공개 지시문으로 묶었고 수치는 팀별 최고 제출의 완전 성공 횟수다. RoboLab 표준 종합에는 부분점수도 반영된다. LSD 역시 종이팩 분리수거와 큐브·블록 통 투입 회차는 완주하지 못했지만, 표준 50회 중 OPG보다 15회를 더 완주했다. 세 과제 개선에 이어 초기 배치와 지시가 다른 과제까지 완주가 늘어나는지 검증할 이유다. MolmoSpaces의 어려운 놓기에서 LSD는 7/9회, OPG는 1/9회 성공했다. 어려운 집기는 각각 2/9회와 1/9회였다. 이 두 과제군에서 벌어진 7회 차이 중 6회가 놓기에서 나왔다. 각 팀의 정책 구성은 이 리플레이로 알 수 없다. [OPG](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=7779620e87e38fda) · [LSD](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=73c691860a32fc00) · [Joki](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=4e0e75dea007a3d4) · [syouya_tobita](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=974724b23807164)

**10위까지 필요한 추가 개선.** 팀 최고 제출은 이번에 바꾼 세 과제에서 3점 만점에 합계 ⅓점을 받았다. 세 과제를 모두 만점으로 올리고 나머지 207회가 팀 최고 기록과 같다고 가정하면 종합은 44.60%다. 그래도 17:34 기준 10위(58.08%)까지 약 13.5%p, 210점 만점에서 약 28.3점이 더 필요하다. 후속 비교에서는 MolmoSpaces의 어려운 놓기에서 물체를 놓은 뒤 안착을 유지한 횟수와 RoboLab에서 다른 물체·지시로도 투입을 완주한 횟수를 기록한다. [제출 후보의 배치별 검증](#팀-최고-모델과의-배치별-비교-및-제출-근거)

공식 규정상 MolmoSpaces 표준 놓기는 물체가 수용 용기에 지지되고 로봇 접촉이 끊긴 상태로 성공 조건을 1초 유지해야 한다. 다음 자체 평가에서는 물체를 들어 올린 장면에 더해 방출 뒤 안착이 유지되는 시간을 기록한다. 결선 진출은 마감 전에 보낸 마지막 유점수 Stage 2 제출을 비공개 과제로 재평가해 결정한다. 남은 제출 기회를 사용할 때는 공개 점수와 함께 새 장면에서의 완주와 기존 과제의 점수도 판단 근거로 삼는다. [공식 채점·결선 규정](https://competition.phail.ai/rules)

11월 28일 이후 실험을 종합해 [팀 OPG 최종 모델 연구플랜](superpowers/plans/2026-12-08-stage2-model-research.md)을 작성했다. 12월 8~14일의 기준 이미지, RoboLab 연속 투입과 MolmoSpaces 놓기 실험, 독립 검증과 최종 제출 판단 기준을 담았다.
