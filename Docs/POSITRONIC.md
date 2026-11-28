# Positronic 플랫폼 조사

*2026-11-28 기준. 출처: [GitHub 저장소](https://github.com/Positronic-Robotics/positronic) README, `docs/evaluation.md`, `docs/local-molmospaces-eval.md`, `docs/connect-your-model.md`, `ARCHITECTURE.md`, [positronic.ro](https://positronic.ro)*

## 한 줄 요약

Positronic은 Positronic Robotics가 만든 **오픈소스 로봇 ML 스택**(Apache-2.0)이자, 그 위에서 돌아가는 **유료 평가 플랫폼**입니다. 실제 로봇과 여러 시뮬레이터에서 정책을 같은 API로 평가합니다. Physical AI Competition의 채점 엔진이고, 실물 로봇 벤치마크 [PhAIL](https://phail.ai)도 이 스택으로 운영됩니다. 시뮬레이터를 직접 만들었다기보다 외부 시뮬레이터와 실제 로봇을 하나로 묶는 계층입니다.

## 구성

| 층 | 내용 |
|---|---|
| 오픈소스 스택 | 순수 Python, ROS 불필요. 스타 91개, 커밋 약 2,000개, 최신 릴리스 v0.4.6(2026-11-12). **알파 단계**라 API가 자주 바뀜 |
| 평가 플랫폼 | Docker 이미지나 모델 서버 주소를 받아 실행하고, 에피소드별 영상, 로봇 데이터, 점수를 돌려줌 |
| PhAIL | 실제 로봇 기반 VLA 공개 리더보드. 논문 arXiv 2605.29710 |

## 평가 환경

| 종류 | 환경 | 비고 |
|---|---|---|
| 시뮬레이터 | MolmoSpaces | Allen AI의 MuJoCo 기반 가정 환경. 대회 Stage 1부터 사용 |
| 시뮬레이터 | RoboLab | NVIDIA Isaac Lab/Isaac Sim 기반. RTX급 GPU 필요. 대회 Stage 2부터 사용 |
| 시뮬레이터 | LIBERO | |
| 시뮬레이터 | Positronic MuJoCo | 자체 시뮬레이터 |
| 실제 로봇 | DROID 셋업 | Franka FR3 + Robotiq 2F-85 + ZED 카메라 3대 |
| 실제 로봇 | 양팔 YAM | |

로컬 연습은 MolmoSpaces가 현실적입니다. RoboLab은 로컬에 띄우기가 무겁습니다.

## 핵심 설계

1. **추론 서버와 제어 클라이언트를 분리.** 모델은 GPU 서버에서 돌고, 로봇(또는 시뮬레이터) 옆의 클라이언트가 관측을 보내고 행동을 실행합니다. WebSocket 또는 gRPC 위에서 msgpack 메시지를 주고받습니다.
2. **시뮬레이터와 실제 로봇이 같은 인터페이스.** 모든 환경이 같은 관측 키를 보내므로 DROID 정책 하나로 LIBERO, RoboLab, MolmoSpaces, 실제 로봇을 재시작 없이 평가합니다. 대회에서 같은 이미지가 시뮬레이션과 결선에 그대로 쓰이는 이유입니다.
3. **행동 chunk 실행은 클라이언트 담당.** 서버는 시간 정보 없는 행동 목록만 돌려주고, 클라이언트 스케줄러(`ChunkedSchedule`, `TrajectoryPlayer`)가 정해진 FPS로 재생합니다. `inference_lead`로 다음 추론을 미리 요청할 수 있고, temporal ensembling이나 RTC(real-time chunking)로 바꿀 수 있습니다.
4. **추론 시간에도 시뮬레이션 시간이 흐름.** 기본 설정이며 대회도 이 방식으로 채점합니다. 로컬에서 `--charge_inference_time=False`를 주면 추론 중 시뮬레이션을 멈추지만, 대회 점수와 맞지 않습니다.
5. **모든 실행이 데이터셋으로 남음.** 영상, 로봇 상태, 행동이 Positronic 데이터셋으로 저장되고 `positronic-dataset-viewer`로 볼 수 있습니다.

## 관측과 행동 형식

### 관측 (클라이언트 → 서버)

| 키 | 형태 | 설명 |
|---|---|---|
| `robot_state.ee_pose` | float32 (7,) | `x, y, z, qw, qx, qy, qz` (쿼터니언 wxyz). 서버가 `ee_frames`를 선언했을 때만 받음 |
| `robot_state.q` | float32 (7,) | 관절 각도 (rad) |
| `robot_state.dq` | float32 (7,) | 관절 속도 (rad/s) |
| `robot_state.status` | int | 0 사용 가능, 1 바쁨, 3 오류 |
| `grip` | float32 | 0 열림 ~ 1 닫힘 |
| `image.exterior`, `image.wrist` | uint8 (H, W, 3) | 카메라 RGB |
| `task` | str | 자연어 과제 설명 |
| `descriptor` | str | 관측을 보낸 로봇 종류 |

### 행동 (서버 → 클라이언트)

```python
{"result": [
    {"robot_command": CartesianPosition(pose=...), "target_grip": 1.0},
    ...
]}
```

- 명령 종류: `CartesianPosition`, `JointPosition`, `JointDelta`, `CartesianDelta`
- 과제를 끝냈다고 판단하면 `end: complete`, 포기하면 `end: give_up`을 보낼 수 있음
- **자주 나는 실수:** 포즈를 읽으면서 서버 메타데이터에 `ee_frames`를 선언하지 않으면 `KeyError('robot_state.ee_pose')`가 나고 실행이 `policy_inference_crash`로 실패함

## 지원 모델과 데이터 도구

- **기반 모델:** OpenPI(π0.5), GR00T N1.7, LeRobot SmolVLA, LeRobot ACT. 자세한 비교는 [MODELS.md](MODELS.md)
- **데이터셋 라이브러리:** 원본 데이터를 한 번 저장하고 codec으로 LeRobot, GR00T, OpenPI 형식으로 변환. 관절 공간이냐 엔드이펙터 공간이냐, 절대값이냐 delta냐를 다시 녹화하지 않고 바꿀 수 있음
- **원격 조작 데이터 수집:** 아이폰, 안드로이드, Meta Quest, PS VR2로 6자유도 조작. MolmoSpaces 안에서도 녹화 가능

## 가격 (대회 밖에서 쓸 때)

| 환경 | 2분 에피소드 1개 |
|---|---|
| MolmoSpaces | $0.16 (모델을 내 서버에 띄우면 $0.08) |
| RoboLab | $1.35 (모델을 내 서버에 띄우면 $0.66) |
| 실제 로봇 (Franka DROID, 양팔 YAM) | $12 |

대회 제출은 무료입니다.

## 대회 참가자에게 유용한 것

- **로컬 MolmoSpaces 평가** (`docs/local-molmospaces-eval.md`)
  - 준비물: amd64 Linux, NVIDIA GPU + Container Toolkit, 디스크 약 80GB
  - `molmo.franka_pick_mini_strict`(20개), `molmo.franka_pick_mini_strict_smoke`(5개)로 보드와 같은 판정 기준의 점수를 낼 수 있음
  - GPU 없이 CPU 렌더링도 가능(`MUJOCO_GL=egl EGL_PLATFORM=surfaceless LIBGL_ALWAYS_SOFTWARE=1`). 대신 느림
- **Nebius Serverless 평가:** GPU 없이 노트북에서 명령 하나로 L40S에서 점수를 냄. GPU 2개분이 시간당 약 $1.55씩 과금
  - GPU 메모리가 48GB라 **24GB를 넘는 모델도 여기서는 통과하지만 대회에서는 실패**
  - 명령이 중간에 끊기면 endpoint가 계속 과금되니 남은 리소스를 꼭 확인
- **시뮬레이터와 실제 로봇의 상관관계:** 실제 로봇 순위가 갈린 정책 14쌍 중 13쌍을 시뮬레이터가 같은 순서로 맞힘

## 링크

- 저장소: <https://github.com/Positronic-Robotics/positronic>
- 대회 가이드: <https://github.com/Positronic-Robotics/positronic/blob/main/docs/nebius-competition.md>
- 평가 문서: <https://github.com/Positronic-Robotics/positronic/blob/main/docs/evaluation.md>
- 모델 연결: <https://github.com/Positronic-Robotics/positronic/blob/main/docs/connect-your-model.md>
- 로컬 MolmoSpaces 평가: <https://github.com/Positronic-Robotics/positronic/blob/main/docs/local-molmospaces-eval.md>
- 플랫폼: <https://positronic.ro>
- 문의: hi@positronic.ro
