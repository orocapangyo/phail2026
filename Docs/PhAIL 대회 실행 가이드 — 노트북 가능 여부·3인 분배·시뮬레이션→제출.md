# PhAIL 대회 실행 가이드 — 노트북 가능 여부·3인 분배·시뮬레이션→제출

> Nov 28, 2026 · @제타메이커랩

## 1. 결론: 노트북만으로는 부족하고, 클라우드 GPU 1대를 붙이면 충분하다

노트북은 **코드 작업, MolmoSpaces 소규모 테스트, 제출 명령 실행을 맡는 조종석**으로 쓴다. 무거운 작업은 클라우드 GPU가 맡는다. VLA 추론 검증, RoboLab 로컬 평가, 파인튜닝, 수 GB짜리 이미지 빌드가 여기에 해당한다.

- **평가 환경 기준:** 주최측은 RTX PRO 6000 24GB 슬라이스 하나에서 에피소드 12개를 동시에 돌린다. 같은 조건을 재현하려면 VRAM 24GB 이상 GPU가 필요하다.
- **모델 요구량:** π0.5 기준 추론은 8GB 초과, LoRA 파인튜닝은 22.5GB 초과, 전체 파인튜닝은 70GB 초과 VRAM이 필요하다. 노트북 GPU(최대 16~24GB)로는 LoRA 학습도 어렵다.
- **RoboLab:** Isaac Sim 5.0 기반이고 Ubuntu 22.04 이상과 NVIDIA RTX GPU가 필수다. 권장 VRAM이 48GB 이상이라 노트북에서는 비현실적이다.
- **권장 구성:** 노트북 3대(팀원별) + 클라우드 GPU 1대(48GB급 L40S 또는 80GB급 A100/H100)를 공유한다. 학습이 없는 날은 꺼서 비용을 아낀다.
- **확인 필요:** 노트북 사양을 아직 모른다. 아래 2절의 명령 결과를 알려주면 어느 행에 해당하는지 확정해 준다.

## 2. 노트북 사양별 가능 범위

| 작업 | A. NVIDIA RTX 12~24GB (4080/4090/5090 노트북) + Ubuntu/WSL2 | B. NVIDIA 8GB 이하 (4060/4070 노트북) | C. Mac(Apple Silicon) 또는 GPU 없음 | 클라우드 GPU (48~80GB) |
| --- | :---: | :---: | :---: | :---: |
| 코드 작성, Git, 문서 | ⭕ | ⭕ | ⭕ | — |
| MolmoSpaces(MuJoCo) 설치·소규모 실행 | ⭕ | ⭕ | ⭕ (Mac 지원, 느림) | ⭕ |
| π0.5 / GR00T 추론 서버 테스트 | ⭕ | △ (8GB 경계, 메모리 부족 가능) | ❌ | ⭕ |
| 주최측 조건 재현 (24GB, 12 에피소드 동시) | △ (24GB 기종만) | ❌ | ❌ | ⭕ |
| RoboLab(Isaac Sim) 로컬 평가 | △ (동작은 해도 느리고 불안정) | ❌ | ❌ | ⭕ (48GB 이상 권장) |
| LoRA 파인튜닝 (22.5GB 초과) | ❌ | ❌ | ❌ | ⭕ |
| amd64 Docker 빌드·push | ⭕ | ⭕ | △ (에뮬레이션, 매우 느림) | ⭕ (권장) |
| `positronic eval run` 제출 | ⭕ | ⭕ | ⭕ | ⭕ |

**사양 확인 명령** (결과를 알려주면 판정해 준다):

```bash
uname -m                      # x86_64 인지 arm64 인지
nvidia-smi                    # GPU 모델과 VRAM
lsb_release -a                # Ubuntu 버전 (Windows면 WSL2 여부)
docker info | grep -i runtime # nvidia 런타임 있는지
df -h ~                       # 여유 디스크 (모델·이미지에 100GB 이상 권장)
```

클라우드 GPU는 **Nebius AI Cloud**를 우선 검토한다. 주최사이고 상품도 Nebius 크레딧이다. 요금은 신청 전에 확인해야 한다.

## 3. 전체 구성도

**노트북은 조종석, 무거운 작업은 클라우드 GPU가 맡는다**

```mermaid
flowchart TD
    NA["노트북 A · 정책·학습 (코드·설정 작성 / 학습 작업 실행)"]
    NC["노트북 C · 평가·분석 (MolmoSpaces 로컬 실행 / 로그·replay 분석)"]
    NB["노트북 B · 인프라·제출 (positronic CLI / 하루 1회 제출)"]

    subgraph CLOUD["클라우드 GPU 1대 (48~80GB, 공유)"]
        direction LR
        C1["LoRA 파인튜닝"]
        C2["정책 서버 테스트"]
        C3["RoboLab 로컬 평가"]
        C4["amd64 이미지 빌드"]
    end

    REG["컨테이너 레지스트리 (GHCR · digest 고정 / 읽기 전용 토큰)"]

    subgraph EVAL["주최측 평가 (Positronic · Nebius)"]
        direction LR
        S2["Stage 2 시뮬레이션 (MolmoSpaces + RoboLab / 24GB 슬라이스 · 12 에피소드 동시)"]
        FIN["결선 실로봇 (12/15~17) (Franka FR3 + Robotiq 그리퍼 / ZED 카메라 3대 · 같은 digest)"]
        S2 -->|"Top 10"| FIN
    end

    NA -->|"SSH"| CLOUD
    NC -->|"SSH"| CLOUD
    CLOUD -->|"push"| REG
    REG -->|"digest로 pull"| EVAL
    NB -->|"eval run (digest 지정)"| EVAL
```

> 점수·로그·replay는 주최측 보드에서 내려받아 C가 분석한다.

*전체 구성도 · 노트북 3대, 클라우드 GPU 1대, 레지스트리, 주최측 평가*

팀원 노트북은 SSH로 클라우드 GPU 1대를 같이 쓴다. 빌드한 이미지는 레지스트리를 거쳐 digest로 주최측에 전달된다. 시뮬레이션과 결선 실로봇에서는 같은 이미지가 실행된다.

## 4. 3인 역할 분배

역할은 정책, 인프라·제출, 평가·기록 세 갈래로 나눈다. 하루 한 번 뿐인 제출을 어느 원리도 막지 않게 하려는 구조다. 대표 계정(상 수령자)은 B가 맡는다. 제출 명령을 실제로 누르는 사람이기 때문이다.

| 역할 | 담당 | 핵심 산출물 | 랩 내 적임 경험 |
| --- | --- | --- | --- |
| **A. 정책·학습 리드** | 베이스 모델 선정(π0.5-DROID / GR00T N1.7 / MolmoAct2), local stack 튜닝(chunk 길이, RTC, 리사이즈), 프롬프트 처리, LoRA 파인튜닝, 데이터 믹스 | 후보 체크포인트와 설정 파일 | ACT→GR00T 전환, 멀티카메라 정책 |
| **B. 인프라·제출 리드 (대표 계정)** | 클라우드 GPU 운영, `positronic` CLI, 정책 서버(8000번 포트, 12 동시 연결, 15초 응답, JPEG), Docker 빌드·push·digest 관리, 매일 제출 | 제출 가능한 이미지, 제출 기록표 | AIC 2컨테이너 Docker, HF 오프라인 모드 |
| **C. 평가·분석·write-up 리드** | 로컬 MolmoSpaces 평가, 클라우드 RoboLab 평가, practice eval·strict 변형, replay·로그 실패 분석, Discord 규정 변경 모니터링, 공개 저장소와 write-up, OMX-AI 부록 | 매일 후보 비교표, 실패 유형 리포트, write-up | AIC 채점 디버깅, LeLab·OMX-AI |

**하루 사이클** (제출 횟수는 매일 09:00 KST에 초기화):

1. **09:00~10:00** — B가 전날 확정한 후보 digest를 제출한다. C는 전날 제출물의 점수·로그·replay를 내려받는다.
2. **10:00~11:00 스탠드업 (15분)** — C가 실패 유형 상위 3개를 공유한다. A가 오늘 시도할 변경 1~2개를 정한다.
3. **낮** — A는 수정·학습을, B는 서버 안정성과 지연시간 개선을, C는 평가 자동화와 문서화를 맡는다.
4. **저녁** — C가 후보 2~3개를 로컬에서 평가한다. MolmoSpaces는 노트북에서, RoboLab은 클라우드에서 돌린다.
5. **밤** — A·B·C가 내일 제출할 후보 1개를 확정한다. B가 이미지를 빌드·push하고 digest를 기록한다. 필요하면 A가 밤새 학습을 걸어둔다.

## 5. 시뮬레이션 시작부터 제출까지 단계별 절차

> 아래 명령 중 `positronic eval run`과 `positronic eval catalog`는 규정 문서에 나오는 이름이다. 나머지 플래그와 경로는 예시다. 공식 Get started 페이지는 이번에 열리지 않았으니, 0단계에서 그 페이지의 정확한 명령으로 바꾼다.

### 0단계. 가입과 환경 준비 (11/28, 전원)

1. 3명이 각자 `competition.phail.ai`에 가입한다. B의 계정을 대표로 해서 팀을 만든다(1인 1계정, 최대 3명).
2. Discord에 들어가 Get started 페이지의 설치 명령, 예제 이미지 이름, policy API 스펙을 팀 저장소 `docs/`에 복사해 둡니다.
3. `positronic` CLI를 설치한다. Python 3.11과 `uv`가 필요하다.

   ```bash
   sudo apt install libturbojpeg ffmpeg
   uv tool install positronic    # 또는 Get started의 설치 방식
   positronic --help
   ```

4. 클라우드 GPU 1대를 띄운다(Ubuntu 22.04, NVIDIA 드라이버, Docker + NVIDIA Container Toolkit). 팀원 3명의 SSH 키를 등록한다.
5. 컨테이너 레지스트리를 정한다. GHCR 비공개 저장소에 읽기 전용 토큰을 만들거나, 공개 저장소를 쓴다.

### 1단계. 예제 이미지로 로컬 시뮬레이션 시작 (11/28~29, B+C)

1. 제공 예제 이미지 3종(π0.5 DROID, GR00T N1.7 DROID, MolmoAct2 DROID)을 클라우드 GPU에서 pull한다.
2. 정책 서버를 띄운다. 인자 없이 시작하고, 네트워크를 끊은 상태로 테스트해야 한다.

   ```bash
   docker run --gpus all --network none -p 8000:8000 <example-image>  # 네트워크 차단 테스트용
   ```

   `--network none`에서는 포트 노출이 되지 않는다. 실제 연결 테스트는 내부 전용 Docker 네트워크를 만들어 외부 인터넷만 막고 한다.
3. practice eval(공개 20 에피소드)과 strict 변형(20·5 에피소드)으로 세 이미지의 점수를 비교한다. 평가보드에 오른 에피소드 목록은 `positronic eval catalog`로 확인한다.
4. MolmoSpaces는 노트북에도 설치해 C가 장면·태스크를 직접 본다.

   ```bash
   git clone https://github.com/allenai/molmospaces.git && cd molmospaces
   uv pip install -e ".[mujoco]"
   ```

5. RoboLab은 클라우드 GPU에만 설치한다(Isaac Sim 5.0 / Isaac Lab 2.2, 자산 약 7GB).

### 2단계. 첫 제출로 채점 기록 확보 (11/29 09:00 KST 이후, B)

1. 가장 좋은 예제 이미지를 digest로 고정해 제출한다.

   ```bash
   positronic eval run <registry>/<image>@sha256:<digest>  # 정확한 인자는 Get started 기준
   ```

2. 이것으로 채점된 제출물이 생기고 write-up 상 자격을 갖춘다. 팀의 기준선 점수도 여기서 정해진다.

### 3단계. 자체 정책 이미지 만들기 (11/30~, A+B)

1. 예제 이미지의 Dockerfile 구조를 따라 자체 이미지를 만든다. 가중치, 패키지, 정규화 통계를 모두 이미지에 넣는다. `HF_HUB_OFFLINE=1`처럼 AIC에서 쓰던 오프라인 설정을 그대로 적용한다.
2. 서버 요구사항을 점검한다.
   - 8000번 포트에서 policy API를 구현한다.
   - readiness는 30분 안에 통과해야 한다. 모델 로딩과 워밍업을 포함한다.
   - 12 에피소드 동시 요청을 처리해야 한다. 요청 큐나 배치 추론으로 한다.
   - 각 응답은 15초 안에 돌려줘야 한다. 목표는 p99 1초 미만이다.
   - 카메라 순서 랜덤에 대응해 외부 카메라 2대를 좌우 구분 없이 처리한다.
   - RoboLab용 end-effector frame을 명시한다.
   - 프레임은 JPEG로 받는다.
3. local stack을 선언한다. 주최측이 공개 코드로 실행하는 부분(action chunking, 이미지 리사이즈 등)이다.
4. amd64로 빌드하고 push한 뒤 digest를 기록한다.

   ```bash
   docker buildx build --platform linux/amd64 -t ghcr.io/<org>/phail-policy:<tag> --push .
   docker buildx imagetools inspect ghcr.io/<org>/phail-policy:<tag>  # digest 확인
   ```

### 4단계. 개선 루프 (12/1~12/9, 전원)

1. 학습 없이 할 수 있는 것부터 한다. chunk 길이와 실시간 chunking(RTC), 그리퍼 임계값, 프롬프트 전처리, 성공 상태 1초 유지 동작이다.
2. 그다음 LoRA 파인튜닝을 한다. 공개 DROID 데이터가 주력이고, 공개 시뮬레이터에서 모은 데이터는 보조로만 섞는다.
3. 주최측 평가 데이터는 학습에 쓰지 않는다. 자기 팀 결과만 허용된다.
4. 로컬에서 MolmoSpaces와 RoboLab 두 보드의 평균이 개선되고 크래시가 없을 때만 제출한다. Stage 2 점수는 두 보드 점수의 평균이다.

### 5단계. 동결과 최종 제출 (12/10~12/13, B 주도)

1. 12/12까지 최종 후보를 제출하고 채점을 확인한다. 최종 출품작은 마감 전 마지막으로 채점된 제출물이다.
2. 12/13은 예비일로 둡니다. 마감 시각(UTC)은 Discord에서 확인한다. 12/13 제출은 채점이 마감 전에 끝나야 최종 출품작으로 인정된다.
3. 같은 digest가 결선의 실로봇에서도 그대로 실행된다. 점수가 조금 낮아도 지연시간과 안정성이 좋은 후보를 고른다.

### 6단계. write-up (마감 후 7일 이내, C 주도)

1. 저장소를 OSI 라이선스(예: Apache-2.0)로 공개한다. 재현 스크립트, 설정 파일, 후보별 점수표, 실패 분석을 담는다.
2. 특허로 가져갈 아이디어는 공개 범위에서 미리 빼거나 먼저 출원한다.

## 6. 제출 파이프라인 흐름도

**로컬 평가를 통과한 후보만 하루 1번의 제출에 쓴다**

```mermaid
flowchart LR
    S1["① 이미지 준비 (예제 → 자체 정책)"]
    S2["② 서버 기동 (오프라인 · 8000 포트)"]
    S3["③ 로컬 평가 (MolmoSpaces · RoboLab)"]
    Q{"개선됐고 크래시 없음?"}
    S4["④ 빌드·push (amd64 · digest 기록)"]
    S5["⑤ eval run 제출 (하루 1회, 09시 리셋)"]
    S6["⑥ 결과 분석 (점수·로그·replay)"]

    S1 --> S2 --> S3 --> Q
    Q -->|"아니오 · 수정 후 재평가"| S2
    Q -->|"예"| S4 --> S5 --> S6
    S6 -->|"다음 개선안"| S1
```

> 크래시·타임아웃도 제출 1회로 세므로 ③을 통과하지 않은 이미지는 보내지 않는다.

*제출 파이프라인 · 6단계, 개선 루프 2개*

루프는 두 개다. 로컬에서 개선되지 않으면 ②로 돌아가 수정 후 다시 평가하고, 제출 결과를 분석한 뒤에는 ①에서 다음 개선안을 시작한다.

## 7. 일정 (11/28~12/20)

**12/13 마감까지 3명이 네 단계를 나눠 맡는다**

| 역할 | 셋업·첫 제출 (11/28~11/30) | 개선 루프 (12/1~12/9) | 동결·최종 제출 (12/10~12/13 마감) | 결선·write-up (12/14~12/20) |
| --- | --- | --- | --- | --- |
| **A 정책·학습** | 모델 3종 비교 / 베이스 선정 | local stack 튜닝 / LoRA 파인튜닝 | 최종 후보 선택 / 신규 학습 중단 | 방법론 정리 / 실험 설정 공개 |
| **B 인프라·제출** | 가입·GPU·CLI / 첫 제출 11/29 | 매일 09시 제출 / 지연·안정성 개선 | 12/12 최종 제출 / 12/13 예비일 | 결선 대응 / 12/15~17 실로봇 |
| **C 평가·분석** | 로컬 평가 구축 / MolmoSpaces | 실패 유형 분석 / 규정 모니터링 | 최종 회귀 테스트 / 지연·크래시 점검 | write-up 작성 / 마감 후 7일 내 |

*11/28~12/20 일정 · 3인 레인 × 4단계 (기간 비례 아님) · 12/13 제출 마감*

마감은 12/13이지만 최종 제출은 12/12에 끝낸다. 마지막 하루는 채점 지연이나 크래시에 대비한 예비일이다.

## 출처

- [대회 규정](https://competition.phail.ai/rules.html)
- [대회 업데이트](https://competition.phail.ai/updates.html)
- [openpi (π0.5) 요구사양](https://github.com/Physical-Intelligence/openpi)
- [RoboLab 요구사양](https://github.com/NVlabs/RoboLab)
- [MolmoSpaces 문서](https://allenai.github.io/molmospaces/)
- [positronic (PyPI)](https://pypi.org/project/positronic/)
- [Nebius 대회 발표](https://nebius.com/blog/posts/physical-ai-competition)
