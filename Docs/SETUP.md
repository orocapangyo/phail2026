# GPU 서버 실행 절차 (팀 OPG)

GPU 서버에서 처음부터 끝까지 따라 하는 절차입니다. 출처는 대회 [Get started](https://competition.phail.ai/start.html)와 positronic의 [nebius-competition.md](https://github.com/Positronic-Robotics/positronic/blob/main/docs/nebius-competition.md), [local-molmospaces-eval.md](https://github.com/Positronic-Robotics/positronic/blob/main/docs/local-molmospaces-eval.md)입니다. 2026-11-28 기준이니 실행 전에 원문이 바뀌지 않았는지 확인하세요.

> **등록, 참가, 제출은 모두 이 GPU 서버에서 합니다.** API 키는 등록한 머신에만 저장되고, 제출도 그 머신에서 해야 합니다. 다른 머신에서 제출하려면 `POSITRONIC_PLATFORM_API_KEY` 환경 변수로 키를 넘겨야 합니다.

## 0. 서버 준비물 확인

- amd64 Linux, NVIDIA GPU + 드라이버 570 이상, [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html)
- git, uv 0.8.5 이상, Docker (buildx 포함), jq
- 디스크 여유 약 80GB 이상 (π0.5 이미지 약 50GB, MolmoSpaces 자원 13GB, positronic 2.5GB, 시뮬레이터 환경 7GB). GR00T 학습까지 하면 400GB 권장
- 컨테이너 레지스트리 push 권한 (예: Docker Hub)

```bash
uname -m                 # x86_64
nvidia-smi
uv --version             # 0.8.5 이상
docker buildx version
docker run --rm --gpus all nvidia/cuda:12.8.0-base-ubuntu22.04 nvidia-smi   # 컨테이너에서 GPU 보이는지
df -h ~
```

## 1. 설치

```bash
uv tool install --managed-python --python 3.13 'positronic @ git+https://github.com/Positronic-Robotics/positronic'
# 나중에 업데이트: uv tool upgrade positronic
```

## 2. 팀 등록

```bash
positronic account register --alias="OPG"
```

- 로그인 링크와 코드가 출력됩니다. **5분 안에** 링크를 열고 로그인하세요. 페이지에 표시된 코드가 명령이 출력한 코드와 같은지 확인합니다.
- 이메일 코드는 competition@phail.ai에서 옵니다. 안 보이면 스팸함을 확인하세요.
- API 키가 서버에 저장되고 경로가 출력됩니다. **키 파일은 비밀로 유지**하세요. 잃어버리면 `positronic account register --rotate`로 새로 받습니다(기존 키는 무효화).

## 3. 대회 참가

```bash
competition-enter          # 공개될 정보 확인
competition-enter --yes    # 참가
```

- 참가하면 팀 이름(OPG)과 참가 날짜가 공개됩니다. 점수가 나온 실행은 점수와 영상이 공개되며, 대회 후에도 공개 상태로 남습니다.
- 약관 동의는 첫 제출 때 합니다(6단계).

## 4. baseline 이미지 빌드와 push (GR00T N1.7 DROID)

`<you>/<image>`는 Docker Hub 저장소 이름으로 바꾸세요.

```bash
git clone https://github.com/Positronic-Robotics/positronic
cd positronic
ls docker/Dockerfile.serve-*          # 예제 레시피 목록 확인 (GR00T 레시피 이름 확인)
docker login
```

가장 빠른 길은 예제 이미지를 그대로 쓰는 것입니다. 각 레시피 파일 첫머리에 빌드 명령이 있으니 그대로 따르세요. π0.5 예시:

```bash
docker buildx build --platform linux/amd64 --provenance=false --sbom=false \
  -f docker/Dockerfile.serve-pi05-droid -t docker.io/<you>/<image>:v1 --push .
```

- GR00T 레시피는 backbone 저장소가 gated라서 **Hugging Face read 토큰**이 필요합니다.
- push 후 압축 크기 확인 (제한 50GB):

```bash
docker buildx imagetools inspect --raw docker.io/<you>/<image>:v1 \
  | jq '([.layers[].size] | add) + .config.size'
```

## 5. 이미지 테스트 (제출 횟수 사용 안 함)

```bash
bash docker/test_policy_image.sh --gpu docker.io/<you>/<image>:v1
```

`the server answered: {"alive_seconds": ...}`가 나오면 통과입니다. 실패 메시지별 대처는 [Get started의 Test 섹션](https://competition.phail.ai/start.html#test-the-image)을 보세요.

추가 확인:
- 모델이 GPU 메모리 **24GB 이하**를 쓰는지 `nvidia-smi`로 확인 (서버 GPU가 더 커도 대회는 24GB)
- PyTorch 이미지는 `sm_120`을 지원해야 함: `python -c "import torch; print(torch.cuda.get_arch_list())"`

## 6. 로컬 strict 점수 내기 (선택이지만 강력 권장)

```bash
export MLSPACES_ASSETS_DIR=~/molmospaces/assets
export MLSPACES_CACHE_DIR=~/molmospaces/cache
mkdir -p "$MLSPACES_ASSETS_DIR" "$MLSPACES_CACHE_DIR"

# 터미널 1: 정책 서버
docker run --rm --gpus all -p 8000:8000 docker.io/<you>/<image>:v1
curl -X POST http://localhost:8000/api/v1/keepalive     # {"alive_seconds": ...} 확인

# 터미널 2: 저장소 루트에서 Positronic 설치 환경의 Python으로 실행 (smoke 5개 → 본 평가 20개)
EVAL_PY="$HOME/.local/share/uv/tools/positronic/bin/python"
"$EVAL_PY" scripts/local_eval.py --eval=molmo.franka_pick_mini_strict_smoke \
  --policy=.remote --policy.address.host=localhost --policy.address.port=8000 \
  --output_dir=~/evals/strict_smoke
"$EVAL_PY" scripts/local_eval.py --eval=molmo.franka_pick_mini_strict \
  --policy=.remote --policy.address.host=localhost --policy.address.port=8000 \
  --output_dir=~/evals/strict

# 에피소드 보기 (https://localhost:8400)
positronic-dataset-viewer --dataset.path=~/evals/strict --ep_table_cfg=@positronic.cfg.dataset_viewer.eval_table
```

호출 제한과 로컬 성적의 비교 범위는 [12월 2일 기준](2026-12-02-simulator-updates.md)을 따릅니다. 마지막 줄의 `score 0.xxx over N episodes`가 점수입니다. 첫 실행은 MolmoSpaces 자원 약 13GB를 내려받습니다.

## 7. 제출

**팀 제출 승인 절차.** 공식·비공개, 신규·복구 이미지는 매 제출 전 후보명·digest·목적과 소모할 횟수 또는 예상 크레딧을 제시해 사용자에게 해당 건의 명시적 승인을 받는다. 일정 도래나 이전 승인은 새 접수의 승인으로 쓰지 않는다. 복구 이미지는 매일 서울 22:00에 승인을 요청하고, 승인 후 접수한다.

```bash
docker buildx imagetools inspect docker.io/<you>/<image>:v1     # digest 확인

positronic eval run --policy-image=docker.io/<you>/<image>@sha256:<digest> \
  --transaction-key="opg-groot-baseline-v1"
```

- **첫 제출은 약관 동의 전이라 거절됩니다.** 약관([terms](https://competition.phail.ai/terms.html))을 읽고 팀이 동의하면 아래를 실행한 뒤 다시 제출하세요.

```bash
competition-enter --accept-terms=<출력된 버전>
```

- `<digest>`에는 `sha256:` 접두사를 빼고 넣습니다.
- transaction key는 이미지마다 새로 만드세요. 같은 key는 같은 제출의 재시도로만 쓰입니다.

## 8. 결과 확인

```bash
positronic eval status --id=<submission id>
positronic eval list
```

- 상태 흐름: `pending` → `running` (`provisioning` → `evaluating` → `persisting`) → `finished` / `errored`
- `evaluating`까지 가면 이미지는 정상 동작한 것입니다.
- 실패하면 `policy_log`부터 확인하세요. 링크는 15분 뒤 만료되니 `status`를 다시 실행하면 새 링크가 나옵니다.

## 다음 단계: GR00T 파인튜닝

절차는 positronic 가이드의 [Fine-tune GR00T on demonstrations](https://github.com/Positronic-Robotics/positronic/blob/main/docs/nebius-competition.md)를 따릅니다. 학습은 배치 64 기준 GPU 메모리 약 50GB가 필요합니다(H100 80GB 권장). 데이터 전략은 [STRATEGY.md](STRATEGY.md)를 보세요.

## 체크리스트

- [ ] 0. 서버 준비물 확인
- [ ] 1. 설치
- [ ] 2. 팀 등록 (OPG)
- [ ] 3. 대회 참가
- [ ] 4. baseline 이미지 빌드와 push
- [ ] 5. 이미지 테스트 통과
- [ ] 6. 로컬 strict 점수 기록: ______
- [ ] 7. 약관 동의 후 첫 제출
- [ ] 8. 보드 점수 기록: ______
