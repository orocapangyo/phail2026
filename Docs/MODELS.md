# 모델 비교

*2026-11-28 기준. 출처: positronic `docs/model-selection.md`, README, 대회 홈페이지와 Rules*

## 1. Positronic 공식 지원 모델

| 항목 | OpenPI (π0.5) | GR00T N1.7 DROID | LeRobot SmolVLA | LeRobot ACT |
|---|---|---|---|---|
| 개발사 | Physical Intelligence | NVIDIA | HuggingFace LeRobot (0.4.x) | HuggingFace LeRobot (0.3.3) |
| 종류 | 범용 기반 모델(VLA) | 범용 로봇 정책 | 작은 VLA (VLM 백본) | Action Chunking Transformer |
| 성능 특성 | 가장 강력하고 일반화가 좋음 | 범용 | 언어 지시로 조작 | 단일 과제 특화 |
| 학습 GPU | 클라우드급 약 78GB (LoRA) | CUDA GPU (배치와 카메라 구성에 따라 실측) | 일반 GPU (RTX 3090/4090) | 일반 GPU (RTX 3090/4090) |
| 학습 시간 | 여러 날 | 0.5~2일 | 몇 시간 | 몇 시간 |
| 추론 GPU | 약 62GB (일반 설정 기준) | CUDA GPU | 4GB 이상 | 4GB 이상 |
| 추론 속도 | 보통 | 보통 | 보통 | 빠름 |
| 카메라 / 행동 | 카메라 3대 사용 가능 | 기본 손목 + 외부 1대, 파인튜닝하면 외부 2대. 관절 위치 예측 | 512×512 이미지 필요 | 단일 과제 위주 |
| 추천 용도 | 복잡한 다중 과제, 일반화 | NVIDIA 스택 선호 | 자연어 조건부 조작 | 빠른 baseline, 적은 자원 |
| 대회 예제 이미지 | `positro/pi05-droid` ✅ | `positro/gr00t-n17-droid` ✅ | 없음 | 없음 |

- 저장소는 **ACT로 시작해 GR00T나 π0.5로 올라가라**고 권합니다. 직접 데이터를 모아 학습하는 경우를 전제로 한 조언입니다.
- π0.5의 "추론 62GB"는 일반 설정 기준이고, 대회용 `pi05-droid` 이미지는 24GB GPU에 맞는다고 Rules에 명시되어 있습니다.
- OpenPI와 GR00T는 Positronic이 관리하는 fork를 씁니다.

## 2. 대회 관점: 쓸 수 있는 모델과 baseline 성적

| 모델 | 대회 24GB GPU | MolmoSpaces | RoboLab | 실제 로봇 (PhAIL) |
|---|---|---|---|---|
| π0.5 DROID | ✅ 예제 이미지 | 17.8% | 55.6% | 결과 없음 |
| GR00T N1.7 DROID | ✅ 예제 이미지 | 25.3% | 44.4% | 10개 중 3개 |
| MolmoAct2 DROID | ✅ 예제 이미지 | 30.6% | 32.4% | 10개 중 4개 |
| Galaxea G0.5 | baseline으로만 표시 | 15.6% | 23.6% | 10개 중 3개 |
| FLUX 3 Action DROID | ❌ 약 35GB 필요 | 없음 | 75.5% | 10개 중 6개 |
| Cosmos 3 Nano DROID | ❌ 약 35GB 필요 | 없음 | 58.3% | 10개 중 5개 |
| *(참고) 대회 상위 팀* | | 약 64~74% | 약 0~56% | |

- 대회 홈페이지의 실물 로봇 점검표(11월 10일 기준) 수치입니다. 11월 25일 엄격 판정(`strict_v1`) 도입 **전** 기준이라 새 보드에서는 낮게 나올 수 있습니다.
- SmolVLA와 ACT는 대회 예제 이미지나 baseline에 없습니다.

## 해석

- **예제 모델을 그대로 내면 상위권과 차이가 큽니다.** baseline은 MolmoSpaces 15~31%, 상위 팀은 64~74%입니다. 결선에 가려면 최고 baseline을 이겨야 하니 파인튜닝이나 추론 최적화가 필요합니다.
- **출발점은 MolmoAct2나 GR00T가 낫습니다.** MolmoSpaces 점수가 가장 높고, 둘 다 24GB에 들어가며, GR00T는 공식 파인튜닝 절차가 있습니다.
- **FLUX 3와 Cosmos 3는 RoboLab과 실물 로봇 성적이 가장 좋지만** 35GB가 필요해 그대로는 제출할 수 없습니다. 양자화 등으로 24GB 안에 넣어야 합니다.
- **ACT와 SmolVLA는 처음부터 학습해야 합니다.** 남은 기간을 생각하면 사전학습된 DROID 체크포인트에서 시작하는 쪽이 현실적입니다.
