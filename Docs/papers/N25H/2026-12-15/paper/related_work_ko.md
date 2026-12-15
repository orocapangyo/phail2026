# N25H와 관련된 논문 19편과 대회 규정

시연을 찾고 재사용하는 방법은 [4], [5], [6]이 가장 가깝다. 관측 변화와 실행 결과를 나누어 평가하는 근거는 [10], [11], [12], [14]에서 찾을 수 있다. 번호는 [논문 본문](N25H_paper_ko.pdf)과 같다. [BibTeX 받기](references.bib)

2026년 12월 14일에 arXiv, RSS·PMLR 논문집, 학술지와 저자 공개본을 확인했다. 주요 검색어는 “robot manipulation retrieval alignment replay”, “visual imitation nearest neighbors”, “robot policy input perturbations”와 “benchmark selection bias”였다. 시연을 고르는 시점, 궤적을 조정하는 방법, 평가에서 측정하는 값의 세 기준으로 문헌을 골랐다. 특정 주제를 중심으로 선별한 목록이며 포괄적인 체계적 문헌고찰은 아니다. 저널과 학회 논문집의 링크는 가능한 경우 DOI도 병기했다. arXiv는 확인한 판본의 식별자다.

## 시연 검색과 정렬

### [1] [Coarse-to-Fine Imitation Learning: Robot Manipulation from a Single Demonstration](https://arxiv.org/abs/2105.06411)

Johns (2021) · arXiv:2105.06411

시연에서 물체와 상호작용하기 시작하는 손끝 자세를 추정한 뒤 동작을 재사용한다. N25H는 목표 손끝 자세를 추정하는 대신 초기 장면과 관절 상태가 비슷한 제어기만 허용한다.

### [2] [The Surprising Effectiveness of Representation Learning for Visual Imitation](https://www.roboticsproceedings.org/rss18/p010.html)

Pari et al. (2022) · Robotics: Science and Systems XVIII · [DOI](https://doi.org/10.15607/RSS.2022.XVIII.010)

VINN은 학습한 시각 표현에서 이웃을 찾아 행동을 국소 가중 회귀로 예측한다. N25H는 시작 시 제어기 하나를 선택하고 이후 그 궤적 안의 제한된 구간에서 진행 위치를 찾는다.

### [3] [Demonstrate Once, Imitate Immediately (DOME): Learning Visual Servoing for One-Shot Imitation Learning](https://arxiv.org/abs/2204.02863)

Valassakis et al. (2022) · arXiv:2204.02863

DOME은 물체 분할과 학습된 시각 서보 제어로 시연 시작 자세를 맞춘 뒤 동작을 수행한다. 영상 정렬을 사용하지만 N25H의 정렬은 카메라 관측 간 차이 비교에 한정되며 로봇을 별도의 병목 자세로 보내지 않는다.

### [4] [On the Effectiveness of Retrieval, Alignment, and Replay in Manipulation](https://arxiv.org/abs/2312.12345)

Di Palo & Johns (2024) · IEEE Robotics and Automation Letters 9(3), 2032–2039 · [DOI](https://doi.org/10.1109/LRA.2024.3349832)

물체에 적합한 동작의 검색, 상호작용 위치 정렬, 동작 재생을 독립된 세 단계로 연구한다. 시연 재사용이라는 문제 설정이 가장 가깝다. 본 연구는 시작 시 제어기 선택과 실행 중 상태 추적을 나눠 각각의 관측 결과를 보고한다.

### [5] [DINOBot: Robot Manipulation via Retrieval and Alignment with Vision Foundation Models](https://arxiv.org/abs/2402.13181)

Di Palo & Johns (2024) · IEEE ICRA, 2798–2805 · [DOI](https://doi.org/10.1109/ICRA57147.2024.10610923)

DINOBot은 DINO의 영상 수준 특징으로 물체를 검색하고 픽셀 수준 대응으로 자세를 맞춘다. N25H의 검색기는 저해상도 RGB 통계와 관절 상태를 이용한다. DINO 특징이나 물체 자세 추정은 사용하지 않는다.

### [6] [Learning a Thousand Tasks in a Day](https://arxiv.org/abs/2511.10110)

Dreczkowski et al. (2025) · Science Robotics 10(108), eadv7594 · [DOI](https://doi.org/10.1126/scirobotics.adv7594)

정렬과 상호작용을 분리하고 시연을 검색할 때 여러 과제로 확장하는 효율을 연구한다. N25H는 반복 평가하는 제한된 과제 집합에서 어느 시연이 선택됐고 어떤 점수를 얻었는지 측정한다.

## 보정과 명령 생성

### [7] [Teach a Robot to FISH: Versatile Imitation from One Minute of Demonstrations](https://www.roboticsproceedings.org/rss19/p009.html)

Haldar et al. (2023) · Robotics: Science and Systems XIX · [DOI](https://doi.org/10.15607/RSS.2023.XIX.009)

FISH는 시연과 행동의 일치도에서 보상을 만들고 기본 정책에 더하는 잔차 정책을 학습한다. N25H의 관절 보정은 기록에서 얻은 기준 궤적과 이득을 쓴다. 환경 보상으로 잔차 정책을 학습하지 않는다.

### [8] [FlowRetrieval: Flow-Guided Data Retrieval for Few-Shot Imitation Learning](https://proceedings.mlr.press/v270/lin25a.html)

Lin et al. (2025) · Proc. 8th CoRL, PMLR 270, 4084–4099

광류 표현으로 비슷한 움직임의 사전 데이터를 찾아 소수 시연 학습에 이용한다. N25H가 제어기를 검색하는 시점은 실행 시작 시다. 광류 기반 학습 데이터 선별과 구분된다.

### [9] [Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware](https://arxiv.org/abs/2304.13705)

Zhao et al. (2023) · arXiv:2304.13705

ACT는 양팔 조작에서 연속된 행동 묶음을 예측하고 시간적으로 결합한다. N25H의 명령 묶음은 기록된 궤적을 구간으로 나눠 제어 주기마다 읽는다. 명령 길이와 경계를 비교할 때 참고했다.

## 평가와 일반화

### [10] [Evaluating Real-World Robot Manipulation Policies in Simulation](https://proceedings.mlr.press/v270/li25c.html)

Li et al. (2025) · Proc. 8th CoRL, PMLR 270, 3705–3728

SIMPLER는 실물과 시뮬레이션의 시각·제어 차이를 줄이고 짝지은 평가에서 정책 성능의 상관을 검토한다. 이번 자료는 시뮬레이션 안의 두 실행을 짝지었다. 실물 성능과의 상관을 추정할 수 없다.

### [11] [LIBERO-Plus: In-depth Robustness Analysis of Vision-Language-Action Models](https://arxiv.org/abs/2510.13626)

Fei et al. (2025) · arXiv:2510.13626

LIBERO-Plus는 조명, 시점, 로봇 초기 상태 등 여러 조건을 통제해 조작 정책의 강건성을 평가한다. 이 연구의 합성 변화는 저장된 세 RGB 영상에 대한 가산 변화와 외부 카메라 순서 교환으로 한정했다.

### [12] [Is Success All You Need? Investigating the Impact of Input Perturbations on VLA Behaviour in Tabletop Manipulation Tasks](https://arxiv.org/abs/2610.01351)

Higham et al. (2026) · arXiv:2610.01351

입력 변화에 대해 성공률이 비슷한 정책도 실제 행동 궤적은 다를 수 있음을 조사한다. 제어기 이름, 첫 명령 묶음, 이후 명령열, 물체 위치를 나누어 확인한 근거와 연결된다.

### [13] [On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation](https://www.jmlr.org/papers/v11/cawley10a.html)

Cawley & Talbot (2010) · Journal of Machine Learning Research 11(70), 2079–2107

모델 선택 과정에서 평가 기준에 과적합할 때 생기는 편향을 설명한다. 직전 저득점 과제를 골라 수정하고 같은 과제로 재평가했으므로 관측 차이의 인과 해석을 제한한다.

### [14] [What Are We Actually Benchmarking in Robot Manipulation?](https://arxiv.org/abs/2606.04233)

Jiang et al. (2026) · arXiv:2606.04233

조작 벤치마크에 대한 점진적 과적합과 자료 출처 의존성 등 평가의 유효성을 진단한다. 해당 과제 ID의 시연이 있었는지 따로 집계하고 독립 검증 자료의 필요성을 제시했다.

## 실험 환경

### [15] [MolmoSpaces: A Large-Scale Open Ecosystem for Robot Navigation and Manipulation](https://arxiv.org/abs/2602.11337)

Kim et al. (2026) · arXiv:2602.11337

MolmoSpaces의 로봇 탐색 및 조작 환경과 벤치마크를 설명한다. 본 논문의 105개 과제는 대회 구성이다. 원 논문의 전체 벤치마크와 동일하게 취급하지 않는다.

### [16] [RoboLab: A High-Fidelity Simulation Benchmark for Analysis of Task Generalist Policies](https://arxiv.org/abs/2604.09860)

Yang et al. (2026) · arXiv:2604.09860

RoboLab은 범용 정책이 다양한 조작 과제에서 보이는 능력을 분석하기 위한 시뮬레이션 기반 평가 환경이다. 과제 표본 수와 부분점수 적용은 대회 규정과 실제 결과 파일에 따랐다.

## 기본 정책의 배경

### [17] [MolmoAct2: Action Reasoning Models for Real-world Deployment](https://arxiv.org/abs/2605.02881)

Fang et al. (2026) · arXiv:2605.02881

MolmoAct2의 시각·언어·행동 정책과 실제 배치 환경에 관한 연구다. N25H 서버에 있는 기본 정책 중 하나다. 본 연구는 원 모델의 독립 성능을 다시 측정하지 않았다.

### [18] [MolmoB0T: Large-Scale Simulation Enables Zero-Shot Manipulation](https://arxiv.org/abs/2603.16861)

Deshpande et al. (2026) · arXiv:2603.16861

대규모 시뮬레이션 데이터를 이용한 조작 정책 학습과 실제 환경으로의 전이를 연구한다. N25H 서버가 사용하는 MolmoBot 계열의 배경 문헌이다. 원 논문의 실물 성능을 N25H의 성과로 합산하지 않았다.

### [19] [π₀.₅: a Vision-Language-Action Model with Open-World Generalization](https://arxiv.org/abs/2504.16054)

Physical Intelligence et al. (2025) · arXiv:2504.16054

π₀.₅는 다양한 환경의 자료로 개방된 환경에서 일반화하는 시각·언어·행동 모델을 연구한다. 서버의 pi05 경로에 관련된 배경 문헌이다. 보조 제어기 실험에서는 이 모델의 행동을 생성하지 않았다.

## 공식 문서

### [20] [Physical AI Competition — Rules](https://competition.phail.ai/rules)

Nebius & Positronic Robotics (2026) · Stage 2, 2026-12-14 열람

두 환경의 평균 점수, RoboLab 표준의 부분점수, 팀 자체 평가 자료 활용 범위를 확인했다. 학술 논문과 구별한 대회 공식 규정이다. N25H 실적은 팀이 보관한 채점 파일에서 검산했다.
