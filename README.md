# Physical AI Competition 2026 (PhAIL)

> Nebius × Positronic Robotics가 공동 주최하는 로봇 정책(policy) 대회
> 공식 사이트: <https://competition.phail.ai>

로봇 정책을 Docker 이미지로 제출하면 주최 측이 시뮬레이션에서 채점해 리더보드에 올립니다. 마지막에는 상위 최대 10팀이 **실제 Franka 로봇 팔**에서 같은 이미지를 돌리고, 실물 로봇 결과로 우승팀을 정합니다.

- 기간: 2026년 10월 ~ 12월
- 총 상금: **$25,000** (Nebius GPU 크레딧 $20,000 + Positronic Eval 크레딧 $5,000, 현금 지급 없음)
- 채점 비용: 무료 (모든 제출물을 Nebius GPU에서 주최 측이 실행)

*이 문서는 2026-11-28 기준 공식 사이트(홈, Get started, Rules) 내용을 정리한 것입니다. 규칙은 시즌 중 바뀔 수 있으니 최신 내용은 [Rules](https://competition.phail.ai/rules.html)와 [Updates](https://competition.phail.ai/updates.html)를 확인하세요.*

---

## 일정

| 날짜 (2026) | 내용 |
|---|---|
| 10월 18일 | 참가 등록 시작 |
| 10월 26일 | 시뮬레이션 라운드(제출) 시작 |
| 11월 15일 23:59 UTC | Stage 1 종료, 시즌 중간 상(Mid-season) 결정 |
| 11월 16일 | Stage 2 시작 (RoboLab 추가) |
| 11월 25일 | Stage 2 평가셋이 `competition.sim_stage_2_v5`로 변경, 엄격한 성공 판정(`strict_v1`) 적용 |
| **12월 13일 23:59 UTC** | **최종 제출 마감** (이후 제출은 결선에 반영 안 됨) |
| 12월 15–17일 | 실제 로봇 결선 |
| 12월 17일 | 시뮬레이션 리더보드 닫힘 |
| 12월 18일 | 결과 발표, 최종 시뮬레이션 보드 공개 |

---

## 상금

| 순위 | Nebius GPU 크레딧 | Positronic Eval 크레딧 | 합계 |
|---|---|---|---|
| 1위 | $10,000 | $2,000 | $12,000 |
| 2위 | $5,000 | $1,000 | $6,000 |
| 3위 | $2,500 | $500 | $3,000 |
| 시즌 중간 1위 (Stage 1 기준) | $1,500 | $1,000 | $2,500 |
| 최우수 오픈소스 write-up | $1,000 | $500 | $1,500 |
| **합계** | **$20,000** | **$5,000** | **$25,000** |

- **1~3위**: 실제 로봇 결선 순위로 결정
- **시즌 중간 상**: Stage 1 보드 상위 최소 5팀의 최고 제출물을 비공개 과제에서 더 많은 에피소드로 재실행해 최고 Total 팀이 수상
- **오픈소스 write-up 상**: 점수가 있는 팀 누구나 가능. 마감 후 7일 안에 OSI 승인 라이선스로 코드와 방법 설명을 공개. 평가 기준은 재현성, 명확성, 다른 팀에게 주는 유용성 (리더보드 점수는 기준이 아님)

---

## 대회 구조

### 시뮬레이션 (2단계, 하나의 Total)

| 시뮬레이터 | 적용 시점 | 내용 | 점수 |
|---|---|---|---|
| **MolmoSpaces** (Allen AI) | Stage 1부터 | 시뮬레이션 가정 환경에서 Franka 팔이 물체를 집어 옮김 | 성공률 |
| **RoboLab** | Stage 2부터 | 시뮬레이션 Franka 팔 작업 | 에피소드 평균 점수 (성공 1점, 표준 과제 실패 시 완료 비율만큼 부분 점수, lab 과제 실패 시 0점) |

- **Stage 1 Total** = MolmoSpaces 점수
- **Stage 2 Total** = (MolmoSpaces + RoboLab) / 2
- 리더보드는 팀별 **최고 Total**을 보여줌. 동점이면 먼저 제출한 팀이 위
- **생각하는 시간도 점수에 반영**: 정책이 계산하는 동안에도 시뮬레이션 시계가 흐름. 느린 정책은 그만큼 과제 수행 시간이 줄어듦

### 성공 판정 (MolmoSpaces 표준 과제, `strict_v1`)

조건이 **1초 동안 매 스텝 연속으로** 만족돼야 성공입니다.

- **물체 집기**: 시작 위치보다 3cm 이상 위, 로봇이 잡고 있음, 다른 물체가 무게의 절반 이상을 받치지 않음
- **용기 위/안에 놓기**: 용기가 무게의 절반 이상을 받침, 물체 중심이 용기 위, 로봇이 물체를 놓은 상태
- **다른 물체 옆에 놓기**: MolmoSpaces 검사 통과 + 로봇이 물체를 놓은 상태
- **문/서랍 열기**: 가동 범위의 30% 이상 열림
- **문/서랍 닫기**: 95% 이상 닫힘

Lab 과제는 자체 검사를 쓰며, 검사를 처음 통과하는 스텝에서 성공 처리됩니다.

### 결선 (실제 로봇)

1. 마감 시점에 팀의 **마지막으로 점수가 나온 Stage 2 제출물**이 최종 제출물이 됨 (더 높은 점수를 받았던 이전 제출물이 있어도 마지막 것이 기준. 실패한 제출물은 최종 제출물을 대체하지 않음)
2. 마감 후 최종 제출물을 비공개 과제에서 더 많은 에피소드로 재실행
3. **최고 baseline을 이긴 상위 10팀**이 결선 진출 (최소 3팀 보장)
4. Positronic 연구실의 DROID 셋업: Franka Research 3 팔 + Robotiq 그리퍼 + ZED 카메라 3대 (외부 2, 손목 1)
5. 결선 점수는 **2분 이내 성공률**. 동점이면 최종 시뮬레이션 Total이 높은 팀이 위
6. 모든 실행은 촬영되며 점수와 영상이 공개됨

---

## 제출물 요구사항

- **amd64 Docker 이미지 1개** (공개 또는 비공개 레지스트리. 비공개면 읽기 전용 자격 증명 제공)
- 이미지 안의 서버가 **포트 8000, 0.0.0.0**에서 [Positronic policy API](https://github.com/Positronic-Robotics/positronic)를 구현
- 인자 없이 시작 (`ENTRYPOINT`/`CMD`로 서버 실행). 플랫폼은 `AUTH_TOKEN` 환경 변수만 넘김
- **실행 중 네트워크 없음**: 가중치, 패키지, 토크나이저 모두 이미지에 포함
- `positronic eval run`으로 **digest 고정** 제출

### 정책 입력/출력

- **입력** (매 호출): 손목 카메라, 어깨 카메라 2대 (좌우 순서는 실행마다 무작위), 로봇 상태 (엔드이펙터 포즈, 관절 각도, 관절 속도), 그리퍼, 자연어 과제 설명
- **출력**: 팔 명령 (목표 포즈 또는 목표 관절 각도) + 그리퍼 목표. 단일 명령 또는 chunk

### 자원 및 시간 제한

| 항목 | 제한 |
|---|---|
| GPU | NVIDIA RTX PRO 6000의 1g.24gb MIG 슬라이스 1개 (24,192 MiB, 연산 1/4). Blackwell, compute capability 12.0 (`sm_120`). PyTorch는 CUDA 12.8 이상(cu128) 빌드 필요. bf16 이하 정밀도 권장 |
| CPU | 14코어 (초과 시 느려질 뿐 중단되지 않음) |
| RAM | 150 GiB, swap 없음 (초과 시 실패, 제출 횟수 차감) |
| 이미지 크기 | 압축 50 GB, 압축 해제 55 GB / 파일 330만 개 이하 |
| 네트워크 | 없음 (warmup 포함 전 구간) |
| Warmup | 30분 (이미지가 머신에 올라온 뒤 첫 readiness 응답까지) |
| 추론 1회 | 관측 전송 직전부터 **15초** (한 번이라도 넘기면 제출 전체가 점수 없이 종료) |
| 세션 시작 | 시뮬레이터당 합계 20분 |
| 로그 | 마지막 4 MiB만 보관 |
| 동시 에피소드 | 복제본당 최대 12개. 한 제출의 에피소드가 여러 복제본에 분산되며 서로 다른 제출이 복제본을 공유할 수 있음 |

---

## 참가 방법 (6단계)

자세한 내용: [Get started](https://competition.phail.ai/start.html), [가이드 원문](https://github.com/Positronic-Robotics/positronic/blob/main/docs/nebius-competition.md)

준비물: amd64 Linux 빌드 머신, git, uv 0.8.5 이상, Docker, 컨테이너 레지스트리 push 권한 (예: Docker Hub)

```bash
# 1. 설치 (Python 3.13, 약 2.5 GB)
uv tool install --managed-python --python 3.13 'positronic @ git+https://github.com/Positronic-Robotics/positronic'

# 2. 팀 등록 (출력된 로그인 링크를 5분 안에 열기, API 키가 이 컴퓨터에 저장됨)
positronic account register --alias="<team name>"

# 3. 대회 참가 (공개되는 정보 확인 후 참가)
competition-enter
competition-enter --yes

# 4. 예제 이미지 빌드 및 push (π0.5 DROID)
git clone https://github.com/Positronic-Robotics/positronic
cd positronic
docker login
docker buildx build --platform linux/amd64 --provenance=false --sbom=false \
  -f docker/Dockerfile.serve-pi05-droid -t docker.io/<you>/<image>:v1 --push .

# 5. 네트워크 차단 상태로 로컬 테스트 (제출 횟수 사용 안 함, GPU 있으면 --gpu 추가)
bash docker/test_policy_image.sh docker.io/<you>/<image>:v1

# 6. digest로 고정해 제출하고 상태 확인
docker buildx imagetools inspect docker.io/<you>/<image>:v1
positronic eval run --policy-image=docker.io/<you>/<image>@sha256:<digest> \
  --transaction-key="<a name for this attempt>"
positronic eval status --id=<submission id>
positronic eval list
```

- 팀의 첫 제출 전에 약관 동의가 필요합니다: `competition-enter --accept-terms=<version>`
- 같은 `--transaction-key`는 같은 제출의 재시도로만 쓰입니다. 새 이미지나 다른 eval은 새 키를 쓰세요.
- 다른 eval 실행: `--eval=<name>` (`positronic eval catalog`로 목록 확인. 리더보드에 반영되지 않지만 제출 횟수는 차감)

### 예제 이미지 (24 GB GPU에 맞는 것)

| 모델 | 이미지 |
|---|---|
| π0.5 DROID | `positro/pi05-droid` |
| GR00T N1.7 DROID | `positro/gr00t-n17-droid` |
| MolmoAct2 DROID | `positro/molmoact2-droid` |

FLUX 3 Action DROID, Cosmos3-Nano DROID는 약 35 GB GPU 메모리가 필요해 대회 실행 환경에 맞지 않습니다.

### 로컬에서 점수 내보기

- `molmo.franka_pick_mini`: 공개 연습 에피소드 20개 (예전 판정 기준이라 보드 점수보다 높게 나올 수 있음)
- `molmo.franka_pick_mini_strict` (20개) / `molmo.franka_pick_mini_strict_smoke` (5개): 보드와 같은 `strict_v1` 판정. GitHub에서 설치한 positronic 필요 (PyPI 릴리스에는 아직 없음)

```bash
"$HOME/.local/share/uv/tools/positronic/bin/python" scripts/local_eval.py --eval=molmo.franka_pick_mini_strict --policy=.remote \
  --policy.address.host=localhost --policy.address.port=8000 \
  --output_dir=~/evals/molmo_strict
```

시간 제한·시뮬레이터 버전·복제본별 시험과 점수 비교 기준은 [12월 2일 로컬 평가 기준](Docs/2026-12-02-simulator-updates.md)을 따릅니다.

### 빌드/학습 환경

- `docker/nebius_vm.sh create`로 Nebius VM(L40S 48 GB, RAM 32 GB, 디스크 200 GB) 생성 가능. 사용 후 `delete` 필수 (켜져 있는 동안 과금)
- GR00T 파인튜닝은 배치 64 기준 GPU 메모리 약 50 GB 필요 (H100 80 GB 권장)

---

## 제출 규칙

- **하루 1회 제출** (00:00 UTC 초기화). 실패한 제출도 차감되며, 플랫폼 측 장애일 때만 돌려줌
- 제출 상태: `pending` → `running` (`provisioning` → `evaluating` → `persisting`) → `finished` / `errored` / `cancelled`
- 이미지 쪽 실패 사유 (`reason_code`, 횟수 차감): `image_unpullable`, `image_too_large`, `policy_setup_crash`, `policy_inference_crash`, `policy_oom`, `latency_budget_exceeded`, `wall_clock_exceeded`
- 플랫폼 쪽 실패 사유: `provision_wedged`, `runner_unresponsive`, `internal_error`, `quota_exceeded`

### 공정성

- 1인 1계정 1팀. 여러 계정으로 제출하면 팀 전체 실격
- 팀원 최대 3명 (계정과 API 키 공유, 상금은 계정 보유자가 수령)
- 마감 7일 전까지 팀 병합 가능 (병합 후 3명 이하)
- 다른 팀과 코드/모델 비공개 공유 금지 (전체 공개는 허용)
- 시뮬레이터, 채점 시스템, 다른 팀 데이터 접근/변조 금지
- 학습 데이터는 사용 권리가 있는 것이면 무엇이든 가능 (공개 모델/데이터셋, 자체 로봇 데이터, 공개 시뮬레이터 데이터, 스크립트 정책 포함). 단, 대회 평가 실행 데이터는 자기 팀 결과 외에는 사용 금지
- Positronic, Nebius 직원도 참가 가능하나 결선 진출 및 수상 불가

---

## 참고: 실물 로봇 점검 결과 (11월 10–13일, 점수 미반영)

11월 10일 기준 상위 10팀 제출물을 실제 Franka 팔에서 10개 과제 × 3 에피소드(에피소드당 최대 4분), RoboLab 12개 과제로 돌려본 결과가 홈페이지에 공개되어 있습니다. 시뮬레이터 검증에서는 실제 로봇으로 구분되는 정책 14쌍 중 13쌍의 순서를 시뮬레이터가 맞혔습니다.

---

## 링크

- 자주 묻는 질문: [FAQ.md](Docs/FAQ.md)
- Positronic 플랫폼 조사: [POSITRONIC.md](Docs/POSITRONIC.md)
- 모델 비교: [MODELS.md](Docs/MODELS.md)
- 팀 OPG 전략: [STRATEGY.md](Docs/STRATEGY.md)
- GPU 서버 실행 절차: [SETUP.md](Docs/SETUP.md)
- 연구일지: [JOURNAL.md](Docs/JOURNAL.md)
- OPG 논문 초안 · [시연 기반 로봇 조작에서 제어기 선택의 안정성과 과제 성과](Docs/papers/N25H/) · [PDF](Docs/papers/N25H/N25H_paper_ko.pdf)
- 홈: <https://competition.phail.ai>
- 시작하기: <https://competition.phail.ai/start.html>
- 규칙: <https://competition.phail.ai/rules.html>
- 공지: <https://competition.phail.ai/updates.html>
- 약관: <https://competition.phail.ai/terms.html>
- API 문서: <https://platform.positronic.ro/docs>
- positronic 저장소: <https://github.com/Positronic-Robotics/positronic>
- Discord: <https://discord.gg/PXvBy4NBgv>
- 문의: competition@phail.ai
