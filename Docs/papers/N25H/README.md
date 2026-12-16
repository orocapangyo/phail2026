# 로봇 조작에서 제어기 선택과 명령, 과제 결과의 관계

**현재 투고지 · IEEE Access**　[한국어 요약](IEEE_Access/README.md) · [영문 원고 PDF](IEEE_Access/N25H_IEEE_Access_draft.pdf) · [편집용 Word](IEEE_Access/N25H_IEEE_Access_draft.docx) · [공개본 ZIP](N25H_IEEE_Access_review.zip) · [추가 실험 결과](IEEE_Access/PILOT.ko.md)

2026년 12월 16일 공개 초안에는 공식 210개 과제의 점수, 로컬 시뮬레이션 568회와 별도 재생 128개 경로의 분석을 담았다. 첫 영상이 같은 36쌍에서 보조 제어기의 응답은 8회에서 16회로 늘었지만, 과제 완료는 각각 28회였다. [수치와 그림 검산 자료](IEEE_Access/Supplementary_File_S1.zip) · [선행 공개본과 비교](IEEE_Access/PRIOR_WORK.ko.md)

학술지에는 아직 투고하지 않았다. 저자 연락처와 원본 실행 기록은 공개본에서 제외했다.

**[12월 15일 개정판](2026-12-15/README.md)** · [영문 논문](2026-12-15/paper/N25H_paper_en.pdf) · [이전 Robotica 초안](2026-12-15/journals/Robotica/README.md) · [학술지 비교](2026-12-15/journals/README.md)

아래는 12월 14일 초안과 당시의 검산 자료다.

OPG 팀의 Physical AI Competition 2026 Stage 2 연구 논문 초안 · 2026년 12월 14일

[논문 바로 읽기](N25H_paper_ko.md) · [PDF 12쪽](N25H_paper_ko.pdf) · [편집용 Word](N25H_paper_ko.docx) · [관련 논문 19편과 대회 규정](related_work_ko.md) · [BibTeX](references.bib)

로봇이 같은 시연을 선택하고 같은 명령을 보내면 물체도 같은 곳에 도착할까? OPG가 제출한 N13T와 N25H의 시뮬레이션 결과 210쌍을 비교하고 초기 관측 420개를 두 정책의 선택기에 다시 입력했다.

| 비교 항목 | N13T | N25H | 차이 |
|---|---:|---:|---:|
| 공식 종합 점수 | 71.2087% | 75.9508% | +4.7421%p |
| 제어기 선택을 바꾼 28개 과제의 원점수 합 | 3.1667 | 20.1667 | +17.0000 |
| 나머지 182개 과제의 원점수 합 | 146.3717 | 139.3300 | −7.0417 |

소스병 옮기기에서 N25H의 관절·집게 명령과 상대 시각은 공개 배치와 공식 평가에서 처음 727개까지 일치했다. 이 구간에 첫 병이 올라간 최대 높이는 각각 20.57cm와 3.04cm였다.

![공개 배치와 공식 평가에서 같은 명령을 실행하는 동안 소스병과 캔이 올라간 높이](figures/03_contact.png)

**해석 범위**　각 과제의 공식 실행은 모델당 한 번이었다. 이전 평가의 시연을 학습에 사용했다. 실물 로봇과 미지 과제에서의 성능은 이 연구로 판단할 수 없다. 9~10쪽의 밝기 실험은 첫 제어기의 선택 유지율을 측정했다. 보정 범위를 확장한 설정으로 공식 평가는 진행하지 않았다.

## 표와 그림 검산

이 폴더에서 Python 3.10 이상으로 다음 명령을 실행한다. 별도 패키지나 네트워크 연결 없이 공개된 수치 자료로 표 2~9를 다시 계산하고 Word의 표·그림 개수와 참고문헌 링크를 확인한다.

```bash
python3 -B analysis/verify.py
```

| 근거 자료 | 내용 |
|---|---|
| [과제별 비교](tables/tasks.csv) · [집단별 합계](tables/groups.csv) · [요약](tables/summary.json) | 표 2~4와 그림 2. 과제 번호는 부문별로 0부터 센다. A와 B는 각각 N13T와 N25H다. |
| [두 모델의 공개 배치](tables/paired_public.csv) · [N25H의 두 환경](tables/public_official.csv) | 표 5~6. `prefix`는 시작부터 목표값과 상대 시각이 모두 같은 명령의 수다. |
| [상대 높이와 물체 간 거리](tables/pose_traces.csv) | 그림 3. 두 실행에서 동일한 물체의 위치를 같은 시각에 비교했다. 높이는 cm, 두 위치 간 거리는 mm다. |
| [설정별 선택 결과의 결합 빈도](tables/decisions.csv) · [민감도](tables/sensitivity.csv) | 표 7~9와 그림 4. 초기 관측 420개에 원본, 양·음 밝기 변화, 카메라 순서 교환 등 20개 조건을 적용했다. |

`decisions.csv`는 한 입력을 세 설정에서 시험한 결과를 한 행에 묶고 같은 조합이 나온 횟수를 `count`로 표시한다. `retain`은 원래 제어기 유지, `switch`는 다른 보조 제어기 선택, `back`은 기본 정책으로 전환, `base`는 기본 정책 유지를 뜻한다. `pre`는 JPEG 변환 전 변화, `swap`은 외부 카메라 순서 교환이다. `wide`는 제출 후 보정 범위를 넓힌 탐색 조건이다.

공개 자료는 논문 수치를 검산하고 그림을 다시 그리는 데 쓰인다. 원본 카메라 영상, 실행 로그, 모델 가중치와 제어기별 식별 기록은 별도로 보관한다. 원본 기록에서 제어기 선택을 다시 실행하려면 해당 자료와 정책 실행 환경이 필요하다.

## 문서 다시 만들기

[원고](source/manuscript.json)와 [문헌 정보](source/references.json)를 편집해 세 판본에 같은 내용을 반영한다. 표에 입력한 수치가 바뀌면 검산을 다시 실행한다. [Typst 원본](N25H_paper_ko.typ)은 SVG 그림을 같은 폴더 구조에 두고 사용할 수 있다.

아래 명령은 Python 3.13과 Linux에서 확인했다. 한글 서체는 Noto Sans CJK KR과 Noto Serif CJK KR을 사용했다. 그림 생성기는 `/usr/share/fonts/opentype/noto/`의 Noto Sans CJK TTC 파일을 읽는다. Word의 영문 서체는 Liberation Serif다. 설치한 서체와 편집기에 따라 Word의 줄바꿈은 달라질 수 있다.

```bash
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -B source/bibliography.py
.venv/bin/python -B source/figures.py
.venv/bin/python -B source/markdown.py
.venv/bin/python -B source/layout.py
.venv/bin/python -B source/word.py
.venv/bin/python -B analysis/verify.py
```
