#let sans = ("Noto Sans CJK KR","Libertinus Serif","DejaVu Sans")
#let serif = ("Noto Serif CJK KR","Libertinus Serif","DejaVu Serif")
#let ink = rgb("#142f43")
#let main = rgb("#172831")
#let muted = rgb("#435a6b")
#let accent = rgb("#056a69")
#let rule = rgb("#c9d8dc")
#let hair = 0.5pt+rule
#set document(title: "시연 기반 로봇 조작에서 제어기 선택의 안정성과 과제 성과",author:"OPG",keywords:("robot manipulation", "demonstration", "N25H"))
#set text(font:serif,lang:"ko",size:10.4pt,fill:main)
#set par(justify:true,leading:0.69em,spacing:0.88em,linebreaks:"optimized")
#set page(paper:"a4",margin:(x:23.5mm,top:25.5mm,bottom:24mm),
 header-ascent:6mm,footer-descent:5.5mm,
 header:context [
   #set text(font:sans,size:8pt,fill:muted)
   #text(weight:"bold",fill:accent,tracking:0.7pt)[OPG] #h(4pt) #text[로봇 조작 연구] #h(1fr) #text[Physical AI Competition 2026   /   Stage 2]
   #v(3.2pt)
   #line(length:100%,stroke:0.7pt+ink)
 ],
 footer:context [
   #set text(font:sans,size:8pt,fill:muted)
   #line(length:100%,stroke:hair)
   #v(3pt)
   #text("연구 논문 초안    ·    2026. 12. 15.") #h(1fr) #text(fill:ink,weight:"bold")[N25H] #h(11pt) #counter(page).display("1 / 1",both:true)
 ])
#let headline(body)=block(above:18pt,below:12pt)[#set text(font:sans,size:17pt,weight:"bold",fill:ink)
#set par(leading:0.55em,justify:false)
#body]
#let subhead(body)=block(above:16pt,below:10pt)[#set text(font:sans,size:12.3pt,weight:"bold",fill:accent)
#set par(justify:false)
#body]
#let foottext(body)=block(above:8pt,below:11pt)[#set text(font:sans,size:9.05pt,fill:muted)
#set par(justify:false,leading:7.4pt)
#body]
#let tblcap(body)=block(above:14pt,below:7.5pt)[#set text(font:sans,weight:"bold",size:9.5pt,fill:ink)
#set par(justify:false,leading:5pt)
#body]
#let titled(body)=block(above:0pt,below:16pt)[#set text(font:sans,weight:"bold",size:24.7pt,fill:ink,tracking:-0.2pt)
#set par(justify:false,leading:0.62em)
#body]
#let engtitle(body)=block(above:7pt,below:13pt)[#set text(font:("Libertinus Serif","Noto Serif CJK KR"),size:15.4pt,fill:accent,weight:"bold",lang:"en")
#set par(justify:false,leading:5.1pt)
#body]
#let byline(body)=block(above:13pt,below:19pt)[#set text(font:sans,size:9.4pt,fill:muted)
#body
#v(6pt)
#line(length:100%,stroke:0.85pt+accent)]
#let english(body)=block(above:6pt,below:6pt)[#set text(font:"Libertinus Serif",size:12pt,fill:main,lang:"en")
#set par(justify:true,leading:8pt)
#body]
#let tablex(cols,aligns,cells,emph,count,sz:9pt,inset-y:4.4pt)=block(breakable:false,above:0pt,below:13pt)[
#set text(font:sans,size:sz,fill:ink)
#set par(justify:false,leading:5.7pt)
#table(columns:cols,align:aligns,
 inset:(x:5pt,y:inset-y),stroke:(x,y)=>(bottom: if y==count or y==0 {0.72pt+accent}else{0.4pt+rule},top:if y==0{0.95pt+ink}else{none}),
 fill:(x,y)=>if y==0{rgb("#e5eff1")}else if y==count and emph{rgb("#eff6f6")}else{white},
 ..cells)]
#let figx(path,caption)=block(breakable:false,above:14pt,below:13pt)[
#align(center,image(path,width:100%))
#foottext(caption)]
#let refentry(n,url,authors,title,detail)=block(above:0pt,below:6.1pt)[
#set text(font:("Libertinus Serif", "Noto Serif CJK KR","DejaVu Serif"),lang:"en",size:10.85pt)
#set par(leading:5.4pt,justify:false)
#grid(columns:(24pt,1fr),[ #text(font:sans,weight:"bold",fill:accent,size:8.9pt)[#n] ],[
#text(weight:"bold",fill:ink,authors) #link(url)[#text(fill:accent,title)] #text(fill:muted,detail)])]


#set text(size:11.3pt)
#set par(leading:0.91em,spacing:1.34em)
#titled[#text("시연 기반 로봇 조작에서") #linebreak() #text("제어기 선택의 안정성과 과제 성과")]

#engtitle[#text("Controller Selection Stability and Task Outcomes") #linebreak() #text("in Demonstration-Based Robot Manipulation")]

#byline[#text("OPG 팀 연구 기록   ·   Physical AI Competition 2026   ·   2026년 12월 15일 개정")]

#subhead[#text("초록")]

#text("로봇이 이전에 성공한 시연을 다시 선택하면 같은 과제에서 같은 성과를 낼 수 있을까? 이 질문을 검토하기 위해 OPG 팀이 제출한 두 조작 정책 N13T와 N25H를 시뮬레이션 과제 210개에서 짝지어 비교했다. N25H는 작업 지시, 세 카메라 영상과 로봇 상태로 시연 기반 제어기를 선택하고 실행 중 관측으로 궤적을 보정한다. 공식 종합 점수는 71.2087%에서 75.9508%로 올랐다. 제출 전에 제어기 선택을 바꾸기로 한 28개 과제에서는 원점수 17점을 얻었고, 나머지 182개에서는 7.0417점을 잃었다.")

#text("두 제출의 초기 관측 420개를 양쪽 정책에 교차 입력했다. 변경 대상 중 5개에서는 제어기를 다르게 골라도 첫 명령 묶음이 같았다. 그중 4개에서는 공개 배치로 실행한 두 모델의 후속 명령이 갈렸다. 소스병 옮기기에서는 N25H가 두 실행에서 같은 명령 727개를 보냈지만 그동안 첫 병의 최대 상승 높이는 20.57cm와 3.04cm였다. 초기 영상의 모든 RGB 값에 같은 정수를 더하거나 빼자 보조 제어기 선택 유지율은 ±3에서 96.3%, ±4에서 46.5%였다. 이는 선택의 일관성, 명령의 일치, 과제 점수를 구분해 측정해야 함을 보여 준다. 이전 평가 기록을 학습에 사용했고 과제당 공식 실행이 모델별 한 번이므로, 관측된 점수 차이를 새 과제에서의 일반화 효과로 해석할 수 없다.")

#foottext[#text("주제어  ·  로봇 조작, 시연 학습, 제어기 선택, 궤적 추적, 시뮬레이션 평가")]

#subhead[#text("Abstract")]

#english[#text("We compared two manipulation policies, N13T and N25H, on 210 paired simulation tasks. N25H selects a controller from demonstration data using language, three camera views and proprioception. N25H scored 75.9508% compared with 71.2087% for N13T. The 28 tasks targeted before submission gained 17 points, while the other 182 lost 7.0417 points. We replayed 420 initial observations through both selectors. Five targeted tasks had identical initial action chunks despite different controller identities. In paired public-layout runs, four of these five diverged later. In a bottle transfer, N25H issued 727 identical timed commands across two runs, yet the first bottle rose by 20.57 cm in one run and 3.04 cm in the other during this interval. Adding a uniform offset of ±3 to each RGB channel preserved 96.3% of initial auxiliary selections, compared with 46.5% at ±4. These results distinguish selection stability from agreement in executed commands and from task outcomes. The comparison reuses prior team evaluations and contains one official run per task and policy. It does not estimate a causal effect on unseen tasks.")]

#pagebreak()

#set text(size:11.4pt)
#set par(leading:0.9299999999999999em,spacing:1.38em)
#headline[#text("1  서론")]

#text("소스병 두 개를 통에 넣는 과제에서 N25H는 공개 배치와 공식 평가에 똑같은 관절·집게 명령을 727회 보냈다. 첫 로봇 상태가 기록된 후 51.2초까지 각 명령의 상대 시각도 같았다. 그러나 첫 병이 올라간 높이는 공개 배치에서 20.57cm, 공식 평가에서 3.04cm였다. 공개 배치에서는 두 병 모두, 공식 평가에서는 한 병만 통에 들어갔다. 명령을 정확하게 재현했다는 사실만으로는 물체가 어디에 놓였는지 알 수 없다.")

#text("시연을 재사용하는 정책은 먼저 현재 상황에 맞는 동작을 찾고, 실행 중에는 관측을 바탕으로 그 동작을 계속할지 결정한다. 이 연구는 세 질문을 다룬다. 전체 점수 변화 중 제출 전에 고른 과제의 몫은 얼마인가? 같은 장면에서 제어기 선택이 바뀌면 첫 명령과 후속 명령도 달라지는가? 입력 영상이 조금 변해도 기존 제어기 선택이 유지되는가?")

#headline[#text("2  관련 연구")]

#subhead[#text("2.1  시연 검색과 실행")]

#text("Johns는 물체와 상호작용을 시작할 때의 손끝 자세를 시연에서 추정했다")#link("https://arxiv.org/abs/2105.06411")[#text(fill:accent,weight:"bold",size:0.87em,"[1]")]#text(". VINN은 학습된 영상 표현에서 이웃을 찾아 행동을 예측했다")#link("https://www.roboticsproceedings.org/rss18/p010.html")[#text(fill:accent,weight:"bold",size:0.87em,"[2]")]#text(". DOME은 물체 분할과 시각 서보 제어를 결합해 시연의 시작 자세에 접근했다")#link("https://arxiv.org/abs/2204.02863")[#text(fill:accent,weight:"bold",size:0.87em,"[3]")]#text(". Di Palo와 Johns의 연구")#link("https://arxiv.org/abs/2312.12345")[#text(fill:accent,weight:"bold",size:0.87em,"[4]")]#text("는 동작 검색, 정렬, 재생을 나누었다는 점에서 이 연구와 가장 가깝다.")

#tblcap[#text("표 1. 주요 선행연구가 시연을 사용하는 방식")]
#tablex((23.5%,37%,39.5%),(left+horizon,left+horizon,left+horizon),(
[#strong[#text("연구")]],
[#strong[#text("시연을 활용하는 단계")]],
[#strong[#text("N25H와의 차이")]],
[#text("VINN ")#link("https://www.roboticsproceedings.org/rss18/p010.html")[#text(fill:accent,weight:"bold",size:0.87em,"[2]")]],
[#text("시각적으로 가까운 관측에서 행동을 추정")],
[#text("N25H는 제어기 하나를 선택한 뒤 그 안에서 진행 위치를 갱신한다.")],
[#text("검색·정렬·재생 ")#link("https://arxiv.org/abs/2312.12345")[#text(fill:accent,weight:"bold",size:0.87em,"[4]")]],
[#text("물체와 동작을 찾고 상호작용 자세를 정렬")],
[#text("시작 자세가 이미 비슷해야 하며 실행 중 오차를 감시한다.")],
[#text("DINOBot ")#link("https://arxiv.org/abs/2402.13181")[#text(fill:accent,weight:"bold",size:0.87em,"[5]")]],
[#text("DINO 영상 특징으로 검색하고 픽셀 대응으로 정렬")],
[#text("저해상도 RGB와 관절 상태를 사용한다. 물체 자세를 직접 추정하지 않는다.")],
[#text("Dreczkowski 등 ")#link("https://arxiv.org/abs/2511.10110")[#text(fill:accent,weight:"bold",size:0.87em,"[6]")]],
[#text("여러 과제에서 정렬과 상호작용을 분리해 시연을 재사용")],
[#text("고정된 과제 집합에서 정책 두 개의 동작과 점수 차이를 추적한다.")]
),false,4,sz:9.05pt,inset-y:6pt)

#text("FISH는 환경과 상호작용하며 잔차 정책을 학습한다")#link("https://www.roboticsproceedings.org/rss19/p009.html")[#text(fill:accent,weight:"bold",size:0.87em,"[7]")]#text(". FlowRetrieval은 학습할 자료를 광류로 선별한다")#link("https://proceedings.mlr.press/v270/lin25a.html")[#text(fill:accent,weight:"bold",size:0.87em,"[8]")]#text(". ACT는 연속된 행동 묶음을 예측한다")#link("https://arxiv.org/abs/2304.13705")[#text(fill:accent,weight:"bold",size:0.87em,"[9]")]#text(". N25H는 기록된 궤적에서 관절 목표와 기준 상태의 차이를 저장한 뒤, 실행 시 관측 오차에 따라 다음 명령 묶음을 조정한다.")

#pagebreak()

#set text(size:11.3pt)
#set par(leading:0.91em,spacing:1.33em)
#subhead[#text("2.2  평가에서 분리할 관측량")]

#text("SIMPLER는 시각과 제어의 차이를 줄인 뒤 시뮬레이션과 실물 결과를 짝지어 평가했다")#link("https://proceedings.mlr.press/v270/li25c.html")[#text(fill:accent,weight:"bold",size:0.87em,"[10]")]#text(". LIBERO-Plus는 조명과 카메라 시점 등 여러 입력 조건을 바꿔 성능을 측정했다")#link("https://arxiv.org/abs/2510.13626")[#text(fill:accent,weight:"bold",size:0.87em,"[11]")]#text(". Higham 등은 비슷한 성공률 뒤에 서로 다른 실행 궤적이 있을 수 있음을 지적했다")#link("https://arxiv.org/abs/2610.01351")[#text(fill:accent,weight:"bold",size:0.87em,"[12]")]#text(". 여기서는 입력을 바꿔 첫 선택을 측정하는 시험과 실제 물체의 움직임을 확인하는 시험을 분리한다.")

#headline[#text("3  시연을 재사용하는 조작 정책")]

#subhead[#text("3.1  제어기 구성과 선택 순서")]

#text("N25H의 확장 제어기 187개에는 118개 과제의 동작 128,917단계가 저장돼 있다. 시연 하나에서 제어기 하나를 구성하며 같은 과제에도 시연이 여러 개일 수 있다. 이 중 157개는 팀의 이전 제출에서, 30개는 공개 환경과 로컬 실행에서 얻었다. N13T는 105개 과제에 대해 확장 제어기 173개를 사용했다. 두 모델에서 이름이 겹치는 제어기는 159개다. 이름이 같아도 내부 가중치는 다를 수 있다.")

#figx("figures/01_policy.svg",[#text("그림 1. N25H의 실행 경로. 최초 관측에서 보조 제어기를 찾지 못하거나 추적이 끝나면 세션에 지정된 기본 정책이 명령 생성을 맡는다. M2는 MolmoAct2 경로에서만 추가로 조회한다.")])

#text("입력은 자연어 지시문, 두 외부 카메라와 손목 카메라의 RGB 영상, 일곱 관절과 집게의 상태다. 지시문에서 관사와 please를 제외하고 단어와 인접한 두 단어의 조합을 부호가 있는 512차원 해시 벡터로 변환한 뒤 정규화한다. 후보 선별에는 지시문 내적 0.975 초과, 최대 관절 차이 0.028rad 미만, 집게 상태 차이 0.09 미만을 사용한다. 과제 ID는 분석 시 결과를 연결하는 데 쓴다.")

#text("영상 검사는 제어기군별로 다르다. 공통 경로는 9×16 RGB 평균과 36×64 영역의 차이를 본다. 표준 과제의 일부는 윤곽을, 실험실 과제의 일부는 카메라별 노출과 물체 특징을 더 확인한다. 별도 경로의 기본 정책은 MolmoAct2, MolmoBot, π₀.₅ 계열이다")#link("https://arxiv.org/abs/2605.02881")[#text(fill:accent,weight:"bold",size:0.87em,"[17]")]#link("https://arxiv.org/abs/2603.16861")[#text(fill:accent,weight:"bold",size:0.87em,"[18]")]#link("https://arxiv.org/abs/2504.16054")[#text(fill:accent,weight:"bold",size:0.87em,"[19]")]#text(". 보조 제어기가 끝나면 기본 정책이 남은 시간을 사용한다.")

#text("공통 영상 비교를 쓰는 제어기는 두 모델 모두 133개였다. N13T에서 N25H로 바꾸면서 RoboLab 표준 전용은 23개에서 30개로, 실험실 전용은 17개에서 24개로 늘었다. 실험실 전용 경로에서는 기존 영상 조건에 맞는 제어기를 먼저 선택하도록 순서도 바꿨다.")

#pagebreak()

#set text(size:11.35pt)
#set par(leading:0.89em,spacing:1.33em)
#subhead[#text("3.2  시연으로부터 얻은 국소 제어기")]

#text("시연의 로봇 상태와 명령을 시뮬레이션 시각에 맞춘다. 관절별로 명령 목표에서 직전 기준 상태를 뺀 잔차를 저장하고, 기준 움직임과 잔차의 관계에서 피드백 이득을 추정한다. 실행 중에는 저장된 궤적에서 현재 관측과 가까운 위치를 찾아 기준 명령에 작은 보정을 더한다.")

#text("시연별로 각 관절의 목표 잔차와 한 시점 동안의 실제 각도 변화량을 짝지었다. 두 값의 곱을 합산해 잔차 제곱합에 0.0001을 더한 값으로 나눈 비율을 r이라 두고, 0.11(1−r)을 0.025에서 0.105 사이로 제한해 이득 K를 정했다. 이는 전체 정책을 새로 학습하는 과정과 별개로 시연별 추적 계수를 추정하는 절차다.")

#text("현재 진행 위치를 c라고 하자. 첫 응답 이후에는 c 전후 세 단계 안에서 후보 j를 고른다. 관절별 절대 오차의 평균을 Qⱼ, 집게 상태 차이를 Gⱼ, 세 카메라 영상 요약값의 평균 절대 차이를 Vⱼ라고 하면, 다음 비용이 가장 작은 위치를 사용한다.")

#block(above:11pt,below:11pt)[#grid(columns:(1fr,28pt),align:(center+horizon,right+horizon),[ $J(j) = Q_j + 0.025 G_j + 0.001 V_j + 0.007 abs(j - c)$ ],[(1)])]

#text("선택한 위치에서 기준 관절각과 관측 관절각의 차이를 e라고 하자. 한 관절의 기준 명령을 ū, 추정 이득을 K, 묶음 안의 순번을 k라고 할 때 보정된 목표 u는 다음과 같다. clip은 값을 지정 구간으로 제한하고 [x]₊는 max(x, 0)이다.")

#block(above:11pt,below:11pt)[#grid(columns:(1fr,28pt),align:(center+horizon,right+horizon),[ $u_k = overline(u)_k + exp(-0.29 k) dot "clip"(K "sign"(e) [abs(e) - 0.006]_+, -0.009, 0.009)$ ],[(2)])]

#text("명령 묶음은 최대 30단계다. 관절 오차가 큰 경우나 시각적 정렬이 반복해서 깨지는 경우에는 추적을 끝낸다. 예를 들어 최대 관절 오차가 0.22rad를 넘으면 즉시 종료한다. 구현은 묶음 경계와 집게 상태도 확인한다. 식 (1)과 (2)는 공통 추적기의 핵심 계산을 나타낸다.")

#text("구현은 선택한 시점부터 저장된 묶음의 끝까지 명령을 만든다. 보정은 관절 일곱 개에만 적용하고 집게에는 저장한 목표값을 쓴다. 보정 전 오차가 0.006rad 이하면 추가 보정량은 0이다. 추적을 중단한 보조 제어기는 같은 세션에서 다시 선택하지 않는다.")

#headline[#text("4  평가 자료와 비교 방법")]

#subhead[#text("4.1  과제와 점수")]

#text("Physical AI Competition 2026의 Stage 2는 MolmoSpaces")#link("https://arxiv.org/abs/2602.11337")[#text(fill:accent,weight:"bold",size:0.87em,"[15]")]#text("와 RoboLab")#link("https://arxiv.org/abs/2604.09860")[#text(fill:accent,weight:"bold",size:0.87em,"[16]")]#text("에서 얻은 점수의 평균을 사용한다")#link("https://competition.phail.ai/rules")[#text(fill:accent,weight:"bold",size:0.87em,"[20]")]#text(". 분석 자료에는 각 환경의 표준 50개와 실험실 55개가 있다. RoboLab 표준에는 하위 목표의 부분점수가 있고 다른 세 부문은 성공 1점, 실패 0점이다. 두 환경의 과제 수가 같으므로 종합 점수는 원점수 합을 210으로 나눈 백분율이다.")

#text("팀이 보관한 채점 결과를 환경·부문·과제 ID로 짝지었다. 모든 과제의 순서와 제한 시간이 두 제출에서 일치했다. 모델별로 과제당 한 번만 공식 실행했으므로 과제 210개의 차이를 기술하고 재실행 성공확률이나 정책 변경의 인과 효과를 추정하지 않았다.")

#pagebreak()

#set text(size:11.35pt)
#set par(leading:0.92em,spacing:1.35em)
#subhead[#text("4.2  제출 전에 정한 비교 집단")]

#text("N25H를 제출하기 전, N3·N9C·N13T의 첫 관측에 두 후보 정책을 적용한 비교 기록이 남아 있다. 세 기록 모두에서 N13T와 다른 제어기를 선택한 28개를 변경 대상으로 고정했다. 보조 제어기를 고르지 않는 경우도 하나의 선택으로 표시했다. 나머지 182개를 기존 선택 집단으로 불렀다. 이 분류로 공식 실행에서의 관측이나 궤적이 같다고 가정할 수는 없다.")

#text("변경 대상은 N13T의 0점 과제 22개와 부분점수 과제 6개였다. 142개 만점 과제는 모두 기존 선택 집단에 속했다. 평가값이 낮았던 사례를 골라 수정하면 다음 측정에서 별도의 개선 없이도 일부 점수가 회복될 수 있다. 모델 선택 편향과 반복된 벤치마크 사용의 한계")#link("https://www.jmlr.org/papers/v11/cawley10a.html")[#text(fill:accent,weight:"bold",size:0.87em,"[13]")]#link("https://arxiv.org/abs/2606.04233")[#text(fill:accent,weight:"bold",size:0.87em,"[14]")]#text("를 고려해 집단별 점수 변화를 따로 집계했다.")

#subhead[#text("4.3  시연에 포함된 과제의 범위")]

#text("대회 규정은 참가 팀이 자체 평가에서 얻은 결과를 학습에 사용할 수 있도록 한다")#link("https://competition.phail.ai/rules")[#text(fill:accent,weight:"bold",size:0.87em,"[20]")]#text(". 같은 과제에서 시연을 얻었는지 확인하기 위해 평가 과제의 부문과 ID를 확장 제어기 목록 및 M2의 채택 시연 목록에 연결했다. M2에서 뽑은 시연 61개는 고유 과제 26개에 해당한다. 이 중 16개는 확장 목록에도 있어 합집합은 128개다.")

#tblcap[#text("표 2. N25H와 M2의 시연 목록에 포함된 과제별 공식 원점수")]
#tablex((32%,11%,19%,19%,19%),(left+horizon,right+horizon,right+horizon,right+horizon,right+horizon),(
[#strong[#text("시연 목록과의 관계")]],
[#strong[#text("과제 수")]],
[#strong[#text("N13T")]],
[#strong[#text("N25H")]],
[#strong[#text("증감")]],
[#text("같은 과제 ID 있음")],
[#text("128")],
[#text("95.8333")],
[#text("110.8333")],
[#text("+15.0000")],
[#text("같은 과제 ID 없음")],
[#text("82")],
[#text("53.7050")],
[#text("48.6633")],
[#text("−5.0417")],
[#strong[#text("전체")]],
[#strong[#text("210")]],
[#strong[#text("149.5383")]],
[#strong[#text("159.4967")]],
[#strong[#text("+9.9583")]]
),true,3,sz:9.35pt,inset-y:6.0pt)

#foottext[#text("과제 ID가 목록에 없더라도 기본 정책의 학습 데이터에 포함됐을 수 있고, 팀은 과거 평가에서 해당 결과를 관측했다. 82개를 독립 시험 집합으로 볼 수 없다.")]

#subhead[#text("4.4  관측을 고정한 교차 재생")]

#text("두 제출에서 과제별 첫 영상을 추출하고 원래 전송 방식에 맞춰 JPEG 품질 90으로 한 번 인코딩하고 복호화했다. 각 관측의 지시, 영상과 상태를 고정하고 두 정책의 선택기와 첫 보조 응답을 다시 계산했다. 210개 과제에 두 관측 출처와 두 정책을 조합해 보조 제어 경로를 840회 계산했다. 양쪽의 기본 정책 경로는 모든 과제에서 일치했다. 보조 응답이 없을 때는 기본 정책으로 넘기는 결정까지만 확인했다.")

#text("제어기 식별자와 실제 명령값은 따로 기록했다. 각 묶음의 행 수와 여덟 개 목표값을 비교하고, 수치 배열을 리틀엔디언 64비트 실수로 변환한 뒤 SHA-256으로 대조했다. 보조 응답을 제공했는지는 각 제출의 실행 로그와 420건 모두 일치했다.")

#pagebreak()

#set text(size:11.3pt)
#set par(leading:0.92em,spacing:1.32em)
#headline[#text("5  결과")]

#subhead[#text("5.1  개선 대상의 이득과 나머지 과제의 손실")]

#text("N25H의 공식 점수는 159.4967/210점으로, N13T보다 원점수 9.9583점, 백분율로 4.7421%p 높았다. 상승한 24개에서 19.9583점을 얻었고 하락한 12개에서 10점을 잃었다. 174개의 점수는 같았다. RoboLab 표준 부문이 전체 순증가 중 7.9583점을 차지했다.")

#tblcap[#text("표 3. 동일한 210개 과제에서 두 공식 제출의 결과")]
#tablex((25.5%,8.6%,14.5%,14.5%,15.5%,21.4%),(left+horizon,right+horizon,right+horizon,right+horizon,right+horizon,right+horizon),(
[#strong[#text("부문")]],
[#strong[#text("수")]],
[#strong[#text("N13T")]],
[#strong[#text("N25H")]],
[#strong[#text("증감")]],
[#strong[#text("상승 / 동일 / 하락")]],
[#text("MolmoSpaces 표준")],
[#text("50")],
[#text("50")],
[#text("49")],
[#text("−1")],
[#text("0 / 49 / 1")],
[#text("MolmoSpaces 실험실")],
[#text("55")],
[#text("40")],
[#text("42")],
[#text("+2")],
[#text("3 / 51 / 1")],
[#text("RoboLab 표준")],
[#text("50")],
[#text("29.5383")],
[#text("37.4967")],
[#text("+7.9583")],
[#text("15 / 30 / 5")],
[#text("RoboLab 실험실")],
[#text("55")],
[#text("30")],
[#text("31")],
[#text("+1")],
[#text("6 / 44 / 5")],
[#strong[#text("전체")]],
[#strong[#text("210")]],
[#strong[#text("149.5383")]],
[#strong[#text("159.4967")]],
[#strong[#text("+9.9583")]],
[#strong[#text("24 / 174 / 12")]]
),true,5,sz:9.35pt,inset-y:6.0pt)

#figx("figures/02_points.svg",[#text("그림 2. N13T 원점수에 집단별 순증감을 더한 결과. 중간 단계는 점수의 산술 분해이며 각 집단만 수정한 모델을 별도로 채점한 값이 아니다.")])

#text("변경 대상 28개의 합계는 3.1667점에서 20.1667점으로 올랐다. 이 중 20개가 상승하고 7개는 같았으며 1개가 하락했다. 상승분 17.5점 중 11.5점은 이전 제출 N9C가 같은 과제에서 이미 기록한 점수 범위에 들어간다. 따라서 이득에는 과거 성공의 회복도 포함된다.")

#text("기존 선택 집단에서는 11개 과제에서 9.5점을 잃고 4개에서 2.4583점을 얻었다. 순손실 7.0417점은 변경 대상 순이득의 41.4%다. RoboLab 실험실은 바꾼 10개에서 5점을 더 얻었지만 나머지 45개에서 4점을 잃어 부문 합계는 1점 올랐다.")

#pagebreak()

#set text(size:11.25pt)
#set par(leading:0.87em,spacing:1.27em)
#subhead[#text("5.2  같은 관측에서 정책만 바꾸면 어떻게 달라지는가")]

#text("N13T의 초기 관측 210개에서 두 정책의 선택을 비교한 뒤, N25H의 초기 관측 210개에서도 같은 절차를 반복했다. 어느 관측을 쓰더라도 기존 선택 182개 중 99개에서 두 정책은 같은 보조 제어기를 골랐고 첫 명령 묶음까지 같았다. 나머지 83개에서는 두 정책 모두 기본 정책으로 넘겼다. 이 83개의 실제 명령이 같았는지는 이 시험으로 알 수 없다.")

#tblcap[#text("표 4. 변경 대상 28개에서 같은 관측에 대한 두 정책의 응답")]
#tablex((54%,23%,23%),(left+horizon,right+horizon,right+horizon),(
[#strong[#text("응답 유형")]],
[#strong[#text("N13T 관측")]],
[#strong[#text("N25H 관측")]],
[#text("한 정책만 보조 명령을 생성")],
[#text("13")],
[#text("12")],
[#text("두 보조 제어기의 첫 명령 묶음이 다름")],
[#text("10")],
[#text("11")],
[#text("두 보조 제어기의 첫 명령 묶음이 같음")],
[#text("5")],
[#text("5")],
[#strong[#text("전체")]],
[#strong[#text("28")]],
[#strong[#text("28")]]
),true,4,sz:9.35pt,inset-y:6.0pt)

#text("반대로 N25H를 고정하고 두 제출의 초기 관측을 바꾸면 기존 선택 집단 중 8개에서 제어기 선택이 달라졌다. 이 8개의 순손실은 1점이었다. 선택이 유지된 174개의 순손실은 6.0417점이었다. 관측에 따라 첫 선택이 달라지는 현상만으로는 기존 선택 집단의 손실 대부분을 설명할 수 없다.")

#subhead[#text("5.3  제어기 이름은 다르지만 첫 명령이 같았던 다섯 과제")]

#text("표 4의 마지막 유형에 속한 다섯 과제는 두 관측 출처에서 동일했다. 공식 원점수는 합계 0.5점에서 4.5점이 됐다. 후속 명령은 두 모델 모두 실행 기록이 남아 있는 공개 기본 배치에서 대조했다.")

#tblcap[#text("표 5. 동일한 공개 배치에서 명령과 그 상대 시각이 연속으로 일치한 구간")]
#tablex((29.5%,11.5%,14.5%,14.5%,12.8%,17.2%),(left+horizon,right+horizon,right+horizon,right+horizon,right+horizon,right+horizon),(
[#strong[#text("과제")]],
[#strong[#text("첫 묶음")]],
[#strong[#text("일치 수")]],
[#strong[#text("종료(초)")]],
[#strong[#text("전체 A")]],
[#strong[#text("전체 B")]],
[#text("소스병 옮기기")],
[#text("22")],
[#text("360")],
[#text("25.07")],
[#text("1,089")],
[#text("727")],
[#text("간식 버리기")],
[#text("17")],
[#text("84")],
[#text("5.93")],
[#text("1,474")],
[#text("978")],
[#text("라임 옮기기")],
[#text("17")],
[#text("29")],
[#text("2.07")],
[#text("471")],
[#text("471")],
[#text("나무 그릇에 과일 담기")],
[#text("27")],
[#text("233")],
[#text("16.27")],
[#text("233")],
[#text("233")],
[#text("나무 주걱 옮기기")],
[#text("26")],
[#text("335")],
[#text("23.40")],
[#text("506")],
[#text("554")]
),false,5,sz:9.35pt,inset-y:6.0pt)

#foottext[#text("A는 N13T, B는 N25H다. 첫 묶음은 교차 재생의 명령 수다. 일치 수는 공개 배치에서 처음부터 일치한 명령 수이며 종료 시각은 마지막 일치 명령의 상대 시각이다.")]

#text("네 과제에서는 첫 응답이 같아도 이후 명령이 달라졌다. 나무 그릇에 과일을 담는 과제에서는 공개 배치의 두 명령열이 전부 일치했다. 두 모델은 이 배치에서는 모두 성공했으나 공식 점수는 각각 0점과 1점이었다.")

#pagebreak()

#set text(size:11.45pt)
#set par(leading:0.94em,spacing:1.34em)
#subhead[#text("5.4  명령이 일치한 동안 물체의 움직임은 같았는가")]

#text("RoboLab 표준에서 변경 대상으로 고른 16개를 공개 기본 배치에서 두 모델로 한 번씩 수행했다. N13T는 완료된 실행 4개를 재사용하고 12개를 추가로 실행했다. N25H의 16개 전체 결과는 제출 접수 후에 확인했다. 이 비교에는 N13T에서 만점에 미달한 과제만 들어 있으며, 전체 과제의 성과를 예측하기 위한 표본은 아니다.")

#tblcap[#text("표 6. 변경 대상 RoboLab 표준 16개의 원점수 합계")]
#tablex((38%,20%,20%,22%),(left+horizon,right+horizon,right+horizon,right+horizon),(
[#strong[#text("실행 환경")]],
[#strong[#text("N13T")]],
[#strong[#text("N25H")]],
[#strong[#text("증감")]],
[#text("공개 기본 배치")],
[#text("8.8333")],
[#text("16.0000")],
[#text("+7.1667")],
[#text("공식 평가")],
[#text("3.1667")],
[#text("13.1667")],
[#text("+10.0000")]
),false,2,sz:9.35pt,inset-y:6.0pt)

#text("공식 평가에서 N25H는 12개를 완수했고 과일 세 개 놓기와 소스병 옮기기에서 각각 ⅔점과 ½점을 받았다. 마우스 옮기기와 캔 두 개 포장하기는 0점이었다. 아래 두 사례에서는 같은 N25H의 공개 배치 기록과 공식 실행 기록을 대조했다.")

#figx("figures/03_contact.svg",[#text("그림 3. 같은 모델이 같은 관절·집게 목표를 같은 상대 시각에 보낸 구간만 표시했다. 세로 점선은 두 실행의 물체 중심 간 3차원 거리가 처음 1cm를 넘은 표본이다. 높이는 각 실행 시작점을 기준으로 한다.")])

#text("소스병은 첫 727개 명령과 상대 시각이 모두 일치했다. 공개 배치의 마지막 명령인 51.20초까지 첫 병의 최대 상승 높이는 공개 배치에서 20.57cm, 공식 평가에서 3.04cm였다. 공식 실행은 그 뒤에도 계속되어 총 1,132개의 명령을 사용했다. 캔 포장에서는 첫 453개 명령이 31.60초까지 일치했지만, 토마토 수프 캔의 위치 차이는 17.73초에 이미 1cm를 넘었다.")

#foottext[#text("시각은 최초 로봇 상태의 시뮬레이션 시각을 0으로 맞췄다. 물체 자세는 평가 후의 분석에만 사용했다. 두 사례의 시작 물체 자세가 같아도 접촉 상태, 관절 추종 오차, 계산 지연을 개별적으로 분리할 수 없다.")]

#pagebreak()

#set text(size:11.4pt)
#set par(leading:0.89em,spacing:1.33em)
#subhead[#text("5.5  영상 밝기 변화와 제어기 선택")]

#text("두 제출에서 수집한 초기 관측 420개를 N25H에 입력하면 각 출처에서 127개씩 총 254개에 보조 명령이 나온다. 나머지 166개에서는 기본 정책으로 넘어간다. 보조 제어기를 고른 254개를 기준으로, 지시와 로봇 상태는 고정한 채 세 영상의 모든 8비트 RGB 값에 같은 정수 δ를 더하고 0부터 255 사이로 잘랐다. 3단계 변화는 픽셀값 3의 변화이며 물리적 조도의 변화율을 뜻하지 않는다.")

#text("가산량의 크기 d가 양수일 때 +d와 −d 두 경우를 합쳐 508개 비교 중 같은 제어기를 다시 선택한 비율을 계산했다. 두 부호와 같은 과제의 관측은 서로 연관되므로 이를 독립적인 508회 실행으로 취급하지 않았다. 제어기 이름이 유지된 모든 쌍에서 첫 명령 묶음도 일치했다.")

#figx("figures/04_sensitivity.svg",[#text("그림 4. 가산량에 따른 첫 보조 제어기 선택 유지율. 점은 실제로 시험한 크기다. 0에서는 변형 전 254개를 사용했다. 확장 조건은 공식 평가 이후 만든 오프라인 비교용 설정이다.")])

#tblcap[#text("표 7. 제출본에서 처음 선택된 보조 제어기의 변화")]
#tablex((19%,22%,20%,19%,20%),(left+horizon,right+horizon,right+horizon,right+horizon,right+horizon),(
[#strong[#text("RGB 변화")]],
[#strong[#text("같은 제어기")]],
[#strong[#text("다른 제어기")]],
[#strong[#text("기본 정책")]],
[#strong[#text("유지율")]],
[#text("±1")],
[#text("494")],
[#text("13")],
[#text("1")],
[#text("97.2%")],
[#text("±2")],
[#text("491")],
[#text("14")],
[#text("3")],
[#text("96.7%")],
[#text("±3")],
[#text("489")],
[#text("15")],
[#text("4")],
[#text("96.3%")],
[#text("±4")],
[#text("236")],
[#text("12")],
[#text("260")],
[#text("46.5%")],
[#text("±6")],
[#text("210")],
[#text("1")],
[#text("297")],
[#text("41.3%")],
[#text("±8")],
[#text("206")],
[#text("0")],
[#text("302")],
[#text("40.6%")],
[#text("±12")],
[#text("81")],
[#text("0")],
[#text("427")],
[#text("15.9%")]
),false,7,sz:9.35pt,inset-y:6.0pt)

#text("±3에서 ±4로 바꾸면 선택 유지가 253건 줄었다. 가장 큰 변화는 기본 정책으로 넘어간 경우가 4건에서 260건으로 늘어난 것이다. 외부 카메라 두 대의 입력 순서만 바꿨을 때는 254건 모두 같은 보조 제어기를 선택했다.")

#pagebreak()

#set text(size:11.35pt)
#set par(leading:0.92em,spacing:1.34em)
#subhead[#text("5.6  보정 조건만 바꾼 탐색 실험")]

#text("입력값 한 단계 차이에서 선택 유지율이 크게 떨어진 이유를 확인하기 위해 제어기군별 조건을 살펴봤다. 공통 영상 비교 경로는 초기 영상의 평균 절대 차이가 3.2 이하이고 카메라별 최댓값이 6.5 이하여야 한다. 이 비교 전에 두 외부 카메라의 차이에서 대표 오프셋을 추정한다. 제출본은 추정한 오프셋의 절댓값이 2 또는 3이고 채널별 차이와 손목 영상 방향 등 추가 조건이 맞을 때만 보정한다.")

#text("다음 세 설정을 같은 저장 영상에서 비교했다. 첫째는 이 공통 보정량을 0으로 고정한 설정, 둘째는 제출본, 셋째는 관측한 급락을 바탕으로 허용 범위를 2–6으로 넓힌 설정이다. 확장 조건은 제출 이후에 정했다. 세 설정은 다른 검사를 공유하며 원래 영상 420개에서 모두 동일한 선택을 했다.")

#tblcap[#text("표 8. 공통 밝기 보정의 허용 범위에 따른 선택 유지 수")]
#tablex((35%,13%,13%,13%,13%,13%),(left+horizon,right+horizon,right+horizon,right+horizon,right+horizon,right+horizon),(
[#strong[#text("보정량의 절댓값")]],
[#strong[#text("±2")]],
[#strong[#text("±3")]],
[#strong[#text("±4")]],
[#strong[#text("±6")]],
[#strong[#text("±8")]],
[#text("보정 끔")],
[#text("485")],
[#text("479")],
[#text("235")],
[#text("210")],
[#text("206")],
[#text("제출본 2, 3")],
[#text("491")],
[#text("489")],
[#text("236")],
[#text("210")],
[#text("206")],
[#text("탐색용 2–6")],
[#text("491")],
[#text("489")],
[#text("462")],
[#text("451")],
[#text("206")]
),false,3,sz:9.35pt,inset-y:6.0pt)

#text("±4에서 제출본이 유지한 236건은 범위 확장 후에도 모두 유지됐다. 여기에 226건이 추가되어 462건이 됐다. 그러나 ±8에서는 두 설정 모두 206건에 그쳤다. ±3과 ±4에서는 JPEG 변환 전에 같은 변화를 가한 경우에도 세 설정의 유지 건수가 변환 후 실험과 같았다.")

#tblcap[#text("표 9. ±4에서 원래 선택한 제어기군별 유지 수")]
#tablex((39.5%,16.5%,20%,24%),(left+horizon,right+horizon,right+horizon,right+horizon),(
[#strong[#text("처음 선택한 제어기군")]],
[#strong[#text("비교 수")]],
[#strong[#text("제출본")]],
[#strong[#text("범위 확장")]],
[#text("공통 영상 비교")],
[#text("256")],
[#text("19")],
[#text("245")],
[#text("실험실 전용 영상 비교")],
[#text("92")],
[#text("92")],
[#text("92")],
[#text("RoboLab 표준 전용")],
[#text("120")],
[#text("120")],
[#text("120")],
[#text("M2 제어기")],
[#text("40")],
[#text("5")],
[#text("5")],
[#strong[#text("합계")]],
[#strong[#text("508")]],
[#strong[#text("236")]],
[#strong[#text("462")]]
),true,5,sz:9.35pt,inset-y:6.0pt)

#text("늘어난 226건은 모두 공통 영상 비교 경로에 속했다. 이는 이 입력에서 초기 선택이 바뀐 지점을 좁혀 준다. 보정 범위를 늘리면 실제로 다른 장면도 같은 장면으로 받아들일 수 있다. 이를 확인하려면 서로 다른 물체·배치를 섞은 평가와 동작이 끝날 때까지의 재실행이 필요하다. 이 실험에는 변경된 설정으로 받은 공식 점수가 없다.")

#pagebreak()

#set text(size:11.45pt)
#set par(leading:0.96em,spacing:1.4700000000000002em)
#headline[#text("6  논의")]

#subhead[#text("6.1  점수 향상을 해석하는 범위")]

#text("N13T에서 만점인 142개 중 9개가 N25H에서 만점을 놓쳤다. N3, N9C, N13T 세 번 모두 만점이던 113개에서도 5개가 하락했다. 과거 성공 과제를 한 점으로 고정하고 변경 과제의 합계만 예측하면 이 손실을 놓치게 된다. 비교 모델이 여러 후보 중 당시 최고였다는 점도 선택 편향을 키울 수 있다.")

#text("28개 변경 과제는 모두 N25H의 확장 시연 목록에 포함된다. 이전 평가에서 같은 과제에 성공한 경험, 새로 고른 시연, 영상 검사와 실행 조건이 함께 달라졌다. 이 비교만으로 시연 개수의 효과나 특정 제어기가 추가한 점수를 분리할 수 없다. 특히 표 2의 두 집단은 난이도와 과제 구성이 달라 대조군으로 사용할 수 없다.")

#text("N25H 서버에는 노란 블록을 컵에 넣으라는 지시가 주어지면 블록에 다시 접근할 수 있도록 별도 규칙이 들어 있다. 첫 응답을 재생한 실험에서는 이런 후속 동작을 실행하지 않았다. 따라서 이 규칙이 공식 점수에 미친 영향은 알 수 없다.")

#subhead[#text("6.2  다음 실험에서 필요한 대조 조건")]

#text("첫째, 변경 대상과 기존 성공 과제를 함께 고정하고 같은 초기 배치에서 정책 순서를 무작위로 바꿔 여러 번 실행해야 한다. 둘째, 과제·물체·배치 단위로 시연과 시험 자료를 분리한 뒤 시연 조회를 끈 기본 정책과 비교할 필요가 있다. 셋째, 밝기 보정 범위를 바꾸기 전에 별도 시험 장면을 확정하고 잘못된 시연 채택률과 최종 과제 점수를 함께 측정해야 한다.")

#text("실행 차이를 설명하려면 실제 집게와 물체의 접촉 시점, 집은 직후의 상승 높이, 이동 중 물체의 자세와 놓인 뒤의 위치를 추적해야 한다. 현재의 기록만으로 계산 지연과 물리적 접촉 차이가 각각 얼마만큼 기여했는지 알 수 없다. 또한 여기서 비교한 공식 결과는 모두 시뮬레이션에 한정된다.")

#headline[#text("7  결론")]

#text("N25H는 N13T보다 종합 점수가 4.7421%p 높았다. 변경 대상에서 얻은 17점 중 7.0417점은 나머지 과제의 순손실로 상쇄됐다. 두 정책은 서로 다른 제어기를 고르고도 같은 첫 명령을 보낼 수 있었고, 한 정책이 같은 명령열을 보내도 물체의 움직임은 달라졌다. 시연 기반 정책을 평가할 때는 무엇을 선택했는지, 어떤 명령을 실행했는지, 물체가 실제로 목표에 도달했는지를 나눠 기록할 필요가 있다.")

#subhead[#text("자료와 재현 범위")]

#foottext[#text("팀 보관본의 제출 ID는 N13T 70a7c67ca793977, N25H 2f6eadb812998399이다. 동봉한 보충 자료에 과제별 점수, 교차 재생 결과, 합성 입력 실험과 계산 코드를 수록했다. 원본 시연과 모델은 별도로 관리한다. 분석은 팀 기록을 바탕으로 작성한 연구 초안이며 외부 동료 심사를 거치지 않았다.")]

#pagebreak()

#set text(size:11.4pt)
#set par(leading:0.92em,spacing:1.3599999999999999em)
#headline[#text("참고문헌")]

#foottext[#text("제목을 누르면 공개 원문 또는 공식 문서로 연결된다. arXiv 번호는 분석에 이용한 판본의 식별자다.")]

#refentry("[1]","https://arxiv.org/abs/2105.06411","Johns (2021).","Coarse-to-Fine Imitation Learning: Robot Manipulation from a Single Demonstration.","arXiv:2105.06411.")
#refentry("[2]","https://www.roboticsproceedings.org/rss18/p010.html","Pari et al. (2022).","The Surprising Effectiveness of Representation Learning for Visual Imitation.","Robotics: Science and Systems XVIII.")
#refentry("[3]","https://arxiv.org/abs/2204.02863","Valassakis et al. (2022).","Demonstrate Once, Imitate Immediately (DOME): Learning Visual Servoing for One-Shot Imitation Learning.","arXiv:2204.02863.")
#refentry("[4]","https://arxiv.org/abs/2312.12345","Di Palo & Johns (2024).","On the Effectiveness of Retrieval, Alignment, and Replay in Manipulation.","IEEE Robotics and Automation Letters 9(3), 2032–2039.")
#refentry("[5]","https://arxiv.org/abs/2402.13181","Di Palo & Johns (2024).","DINOBot: Robot Manipulation via Retrieval and Alignment with Vision Foundation Models.","IEEE ICRA, 2798–2805.")
#refentry("[6]","https://arxiv.org/abs/2511.10110","Dreczkowski et al. (2025).","Learning a Thousand Tasks in a Day.","Science Robotics 10(108), eadv7594.")
#refentry("[7]","https://www.roboticsproceedings.org/rss19/p009.html","Haldar et al. (2023).","Teach a Robot to FISH: Versatile Imitation from One Minute of Demonstrations.","Robotics: Science and Systems XIX.")
#refentry("[8]","https://proceedings.mlr.press/v270/lin25a.html","Lin et al. (2025).","FlowRetrieval: Flow-Guided Data Retrieval for Few-Shot Imitation Learning.","Proc. 8th CoRL, PMLR 270, 4084–4099.")
#refentry("[9]","https://arxiv.org/abs/2304.13705","Zhao et al. (2023).","Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware.","arXiv:2304.13705.")
#refentry("[10]","https://proceedings.mlr.press/v270/li25c.html","Li et al. (2025).","Evaluating Real-World Robot Manipulation Policies in Simulation.","Proc. 8th CoRL, PMLR 270, 3705–3728.")
#refentry("[11]","https://arxiv.org/abs/2510.13626","Fei et al. (2025).","LIBERO-Plus: In-depth Robustness Analysis of Vision-Language-Action Models.","arXiv:2510.13626.")
#refentry("[12]","https://arxiv.org/abs/2610.01351","Higham et al. (2026).","Is Success All You Need? Investigating the Impact of Input Perturbations on VLA Behaviour in Tabletop Manipulation Tasks.","arXiv:2610.01351.")
#refentry("[13]","https://www.jmlr.org/papers/v11/cawley10a.html","Cawley & Talbot (2010).","On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation.","Journal of Machine Learning Research 11(70), 2079–2107.")
#refentry("[14]","https://arxiv.org/abs/2606.04233","Jiang et al. (2026).","What Are We Actually Benchmarking in Robot Manipulation?","arXiv:2606.04233.")
#refentry("[15]","https://arxiv.org/abs/2602.11337","Kim et al. (2026).","MolmoSpaces: A Large-Scale Open Ecosystem for Robot Navigation and Manipulation.","arXiv:2602.11337.")
#refentry("[16]","https://arxiv.org/abs/2604.09860","Yang et al. (2026).","RoboLab: A High-Fidelity Simulation Benchmark for Analysis of Task Generalist Policies.","arXiv:2604.09860.")
#refentry("[17]","https://arxiv.org/abs/2605.02881","Fang et al. (2026).","MolmoAct2: Action Reasoning Models for Real-world Deployment.","arXiv:2605.02881.")
#refentry("[18]","https://arxiv.org/abs/2603.16861","Deshpande et al. (2026).","MolmoB0T: Large-Scale Simulation Enables Zero-Shot Manipulation.","arXiv:2603.16861.")
#refentry("[19]","https://arxiv.org/abs/2504.16054","Physical Intelligence et al. (2025).","π₀.₅: a Vision-Language-Action Model with Open-World Generalization.","arXiv:2504.16054.")
#refentry("[20]","https://competition.phail.ai/rules","Nebius & Positronic Robotics (2026).","Physical AI Competition — Rules.","Stage 2, 2026-12-14 열람.")

#subhead[#text("감사의 글")]

#foottext[#text("공식 로봇 데이터와 평가의 출처는 Positronic Robotics다. 분석 대상은 시뮬레이션 실행이며, 별도 비교에는 OPG의 로컬 실행을 사용했다.")]

#foottext[#text("The robot evaluations in this work ran on the Positronic Robotics platform (https://positronic.ro).")]
