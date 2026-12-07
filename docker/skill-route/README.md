# C2의 지시별 π0.5 후보

공식 C2 이미지 `robertchoi0631/molmoact2-droid-steps5@sha256:147002aa5b9d41707ba03b71ee1face0e6ad649b6afebdf4053394acb4079710` 위에 `/opt/molmobot/route.py` 한 파일을 추가한다. C2에 포함된 π0.5 가중치와 MolmoBot·MolmoAct2 서버를 그대로 사용한다.

| `SKILL_ROUTES` | C2의 바나나 먼저→큐브 경로에 더하는 π0.5 지시 |
|---|---|
| `cube_or_banana` | 큐브 **또는** 바나나를 그릇에 넣기. 공개 default·specific 문구 2개 |
| `bowl_bin` | 그릇을 회색 통에 넣기. 공개 default·specific 문구 2개 |
| `both` | 위 두 과제. Dockerfile의 기본 옵션 |
| `yellow_stack` | 노란 블록을 빨간 블록 위에 쌓기. 기존 노란 블록 후보의 문구 3개. 짧은 표현 `Stack blocks: yellow on red`도 색과 방향을 명시한다. |
| `none` | 기존 C2 경로만 사용 |

라우팅은 대소문자·공백·끝 마침표를 정규화한 전체 지시문을 비교한다. MolmoSpaces DROID라는 기존 식별자가 오면 C2의 Molmo 경로를 쓴다. 다른 지시는 C2의 기존 선택기를 거친다. `BANANA_ENABLE_PI05`의 기본값은 1이다. 이 값을 0으로 설정하면 기존 바나나 경로까지 꺼지므로 같은 이미지의 C2 대조군에는 `SKILL_ROUTES=none`을 사용한다.

## 빌드와 CPU 검증

저장소 루트에서 실행한다. 빌드 스크립트는 amd64, 부모 digest, 컨텍스트 파일 시각·권한, 이미지 생성 시각을 고정한다. 빌드 인자가 이미지의 기본 분기를 정한다. 같은 이미지에서 한 번만 바꾸려면 기동 시 `-e SKILL_ROUTES=none` 등의 값을 전달한다.

```bash
python3 -B -m unittest discover -s docker/skill-route
bash docker/skill-route/build.sh cube_or_banana
bash docker/skill-route/build.sh yellow_stack
```

| 빌드 | 로컬 태그 (`phail-local/dec07-research`) | 로컬 이미지 config ID |
|---|---|---|
| OR 단독 기본값 | `skill-route-cube-or-banana-frozen` | `sha256:6a8748f607d064e7d0479e7c75c871d816a4d661e873528ec2a5281f3f7759ae` |
| 노란 블록 단독 기본값 | `skill-route-yellow-stack-frozen` | `sha256:3ad4db9931cb4d029487630dd5ef118cc94bd2416662b3580dcab5bf19aa45b6` |
| 최초 두 과제 실험용 빌드 | `skill-route-both` | `sha256:12b2ac6fca7364748e0ff1822a5c9746682d614ab4ec7928751f65c7e35209d7` |

최초 실험 이미지는 노란 블록 모드와 컨텍스트 정규화를 추가하기 전에 만들었다. 표에 적은 세 ID의 종류는 모두 로컬 config SHA-256이다. 레지스트리에서 사용한 부모 매니페스트 digest는 첫 문단에 적었다.

## 단독 π0.5와 공유하는 동작

첫 외부 카메라와 손목 카메라의 RGB, 7개 관절 위치, 관측 그리퍼 값, 원래 지시문을 `pi05_droid_jointpos`에 전달한다. π0.5가 돌려준 전체 청크의 절대 관절 위치를 DROID 임피던스 제어로 15 Hz에서 실행한다. 그리퍼 명령은 모델 출력이 0.5를 초과할 때 1, 그 외에는 0이다. 관측 그리퍼는 연속값 그대로 보낸다.

단독 이미지는 224픽셀 경계로 줄인 후 JPEG 전송하고, C2는 640픽셀 경계에서 JPEG 전송한 뒤 서버에서 224픽셀로 줄여 패딩한다. 같은 장면에서도 입력 픽셀이나 추론 난수, 가중치 적재·웜업 순서, 응답 지연이 다를 수 있다. 단독 모델의 채점과 통합 이미지의 채점은 각각 기록한다.
