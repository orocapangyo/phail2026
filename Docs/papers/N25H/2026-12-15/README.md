# N25H 연구 자료와 이전 투고 초안

OPG · Physical AI Competition 2026 Stage 2 · 2026년 12월 15일 개정

**현재 투고지는 IEEE Access다.** [12월 16일 추가 분석](../IEEE_Access/README.md) · [영문 원고](../IEEE_Access/N25H_IEEE_Access_draft.pdf) · [공개본 ZIP](../N25H_IEEE_Access_review.zip). 아래 자료와 기존 압축파일은 투고지 결정 전 연구 기록이다.

공식 시뮬레이션 210개 과제에서 N25H는 **75.9508%**를 기록했다. N13T의 71.2087%보다 **4.7421%p** 높다. 개선 대상으로 선정한 28개에서 원점수 17점을 얻었고, 나머지 182개에서 7.0417점을 잃었다. 원고는 같은 명령을 보냈을 때도 물체의 움직임과 점수가 달라진 사례를 다룬다.

| 자료 | 바로 보기 |
|---|---|
| 국문 연구본 12쪽 | [PDF](paper/N25H_paper_ko.pdf) · [Word](paper/N25H_paper_ko.docx) · [본문](paper/N25H_paper_ko.md) · [관련 연구](paper/related_work_ko.md) |
| English research draft, 12 pages | [PDF](paper/N25H_paper_en.pdf) · [Word](paper/N25H_paper_en.docx) · [Text](paper/N25H_paper_en.md) · [Data guide](paper/README.en.md) |
| Robotica 영문 초안 16쪽 | [PDF](journals/Robotica/N25H_Robotica_draft.pdf) · [Word](journals/Robotica/N25H_Robotica_draft.docx) · [커버레터](journals/Robotica/Cover_letter.docx) · [그림 설명](journals/Robotica/Figure_captions.pdf) · [보충자료 S1](journals/Robotica/Supplementary_File_S1.zip) |
| 투고 검토 | [학술지별 등재·비용·기간](journals/README.md) · [교신저자와 제출 전 확인 사항](journals/Robotica/README.md) |
| 방법과 검산 | [기술 설명](WRITEUP.md) · [검산 안내](paper/README.md) · [과제별 점수](paper/tables/tasks.csv) · [재현 환경](INSTALL.md) · [로컬 실험 결과](evidence/README.md) |
| 공개 준비 | [공개 범위](REVIEW.ko.md) · [외부 자료 출처](THIRD_PARTY.md) · [주최 측 문의 초안](ORGANIZER.ko.md) |

## 파일 받기

[전체 연구 자료 ZIP](N25H_research_materials.zip) · [Robotica 검토용 ZIP](N25H_Robotica_review.zip) · [파일별 SHA-256](SHA256SUMS)

두 ZIP 모두 문서와 파생 자료를 담았다. Robotica 검토용 ZIP은 학술지 비교, 원고, 커버레터, 그림, 보충자료를 모은 검토본이다. 투고할 때는 제출 화면에서 요구하는 파일만 선택한다. 각 압축파일 안의 SHA256SUMS로 압축을 푼 파일을 대조할 수 있다.

## 공개 범위

- 과제별 공식 실행은 모델당 한 번이며 일부 과제의 이전 시연을 학습에 사용했다. 로컬 재현 실험에서 두 이미지의 명령 1,529개가 일치했다. 선택한 세 과제의 결과로 전체 공식 점수나 실물 성능을 추정할 수 없다.
- 이 판에는 소스 코드, 학습 가중치, 컨테이너 레이어, 원본 영상·실행 로그와 개인 저자 정보를 포함하지 않았다. 이후 공개된 [N25H 원본 코드와 빌드 스크립트](https://github.com/orocapangyo/phail2026/tree/c5d948b7f9aa3d7279c66608e5ecf1d91c967bca/reproducibility/N25H)에는 [Apache 2.0](licensing/README.md)이 적용된다.
- 기존 파일과 압축본은 12월 15일 당시의 연구 기록이다. 투고 준비 현황과 후속 실험은 [12월 16일 공개 초안](../IEEE_Access/README.md)에 정리했다.

공식 로봇 데이터와 평가는 Positronic Robotics에서 제공했다. 분석 대상은 시뮬레이션이며 공개 배치에서의 실험은 OPG가 별도로 수행했다.

The robot evaluations in this work ran on the Positronic Robotics platform (https://positronic.ro).
