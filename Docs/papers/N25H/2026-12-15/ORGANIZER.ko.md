# 주최 측 연락용 초안

2026년 12월 15일 · 두 문안 모두 **미발송** · 공식 문의처 [competition@phail.ai](mailto:competition@phail.ai)

[12월 8일 공지](https://competition.phail.ai/updates#final-entries-credits-limit)는 공개 논문에 평가·로봇 데이터 출처를 밝히고, 지정 문구를 넣고, 출판 시 링크를 알려 달라고 요청한다. 12월 15일 [국·영문 개정판](https://github.com/orocapangyo/phail2026/tree/main/Docs/papers/N25H/2026-12-15/paper)에 지정 문구를 반영했다. 아래 문안은 주최 측에 문의할 때 사용할 예시다.

## 1. 평가 자료와 외부 의존성에 관해 먼저 보낼 수 있는 문의

**Subject**　OPG N25H — clarification on reproducibility and derived evaluation data

Dear Physical AI Competition team,

Team OPG has prepared a methods report for our scored Stage 2 submission N25H (2f6eadb812998399). Our source build reconstructs the two policy layers and matches the submitted manifest using a digest-pinned base and separately obtained fitted parameter files. We have also built a runnable Docker image from the source and scored it on three public RoboLab layouts.

We have shared documents and derived tables only. If we also release the original code under an OSI-approved licence, would this arrangement be suitable for the open-source write-up prize? In particular, does the use of externally referenced base layers and fitted inputs meet the reproduction criterion when a reviewer can retrieve them without a team login?

We would also appreciate guidance on sharing derived numerical summaries of our own evaluations and links to the fitted controller files. They contain downsampled visual references and motion data. We intend to exclude raw images, videos, credential material and private evaluation logs. Please let us know if there are additional platform-specific permissions or restrictions to consider.

Our report credits Positronic Robotics for the official robot data and evaluations and includes the requested acknowledgement.

Best regards,

Team OPG

---

## 2. 공개 주소를 확인한 뒤 보낼 링크 안내

발송 전 공개 주소를 확인한다. 출판사 DOI가 발급되면 별도로 전달한다.

**Subject**　OPG N25H — methods report and research data

Dear Physical AI Competition team,

We are sharing OPG’s methods report and derived tables for our scored Stage 2 submission N25H (2f6eadb812998399). The paper compares two simulation policies over 210 tasks. It examines why controller selection, command agreement and task outcomes can differ.

- [Research materials](https://github.com/orocapangyo/phail2026/tree/main/Docs/papers/N25H/2026-12-15)
- [Methods and negative results](https://github.com/orocapangyo/phail2026/blob/main/Docs/papers/N25H/2026-12-15/WRITEUP.md)
- [English and Korean research drafts and numerical tables](https://github.com/orocapangyo/phail2026/tree/main/Docs/papers/N25H/2026-12-15/paper)

This collection excludes policy code, weights and raw logs. The report credits Positronic Robotics as the source of the official robot data and evaluations and includes the requested acknowledgement. The public-layout checks are reported separately from the competition results.

Best regards,

Team OPG

---

## 수상 후보 연락을 받으면

[공식 약관 9조](https://competition.phail.ai/terms)에 따르면 첫 수상 후보 통지일부터 7일 안에 답해야 한다. 요청을 받으면 요청일부터 30일 안에 방법·구조·학습 자료와 주요 설정을 설명하고 신원·자격 및 필요한 서식을 확인한다. 코드와 학습 기록의 비공개 열람은 요청받았을 때만 제공한다.

- [기술 설명](WRITEUP.md)과 [재현 환경](INSTALL.md)에서 연구 방법과 실행 조건을 확인한다.
- 공식 발신자와 전달 경로를 확인하고 요청된 범위만 비공개로 제공한다.
