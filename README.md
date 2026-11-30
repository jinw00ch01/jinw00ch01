<img src="https://capsule-render.vercel.app/api?type=waving&color=0:E34C26,10:DA5B0B,30:C6538C,75:3572A5,100:A371F7&height=100&section=header&text=&fontSize=0" width="100%" />

<p align="center">
  🌐 <b>한국어</b> · <a href="https://github.com/jinw00ch01/jinw00ch01/blob/main/README.en.md">English</a> · <a href="https://github.com/jinw00ch01/jinw00ch01/blob/main/README.zh.md">中文</a> · <a href="https://github.com/jinw00ch01/jinw00ch01/blob/main/README.ja.md">日本語</a>
</p>

<p align="center">
  <img src="https://github.com/jinw00ch01.png" width="160" alt="jinw00ch01" />
</p>

<h1 align="center">🤖 jinw00ch01 | Physical AI Engineer 🦾</h1>
<h3 align="center"><i>"로봇에 지능을 입히는 Physical AI 공학자 · Robotics × AI"</i></h3>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&size=20&pause=1000&center=true&vCenter=true&width=700&lines=Physical+AI+Engineer;Robotics+%28ROS+2%29+%C3%97+AI;Embodied+AI+%C2%B7+Cobot+Control+%C2%B7+Reinforcement+Learning;AI+Modeling+%C2%B7+LLM+Services+%C2%B7+Full-Stack+Web;Doosan+ROKEY+Bootcamp" />
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=jinw00ch01&label=Profile%20views&color=0e75b6&style=flat" />
  <img src="https://img.shields.io/github/followers/jinw00ch01?label=Followers&style=social" />
  <img src="https://img.shields.io/github/stars/jinw00ch01?label=Stars&style=social" />
</p>

---

## 💖 About Me

- 🤖 로봇과 AI를 결합하는 **Physical AI 공학자**를 지향합니다.
- 🦾 관심 분야: **로보틱스(ROS 2)** · **협동로봇 제어** · **Embodied AI** · **LLM · Vision 응용**
- 🔧 **인식(Perception) → 판단 → 제어**로 이어지는 로봇 파이프라인과, 그 위에 올라가는 AI 서비스를 함께 만듭니다.
- 🚀 **두산로보틱스 ROKEY 부트캠프**에서 Doosan 협동로봇 · ROS 2 · AI 기반 자동화를 다뤘습니다.
- 🏆 영상·이미지·텍스트·정형 데이터를 다루는 **AI 경진대회**에 꾸준히 참가하며 모델링과 실험 운영을 익혔습니다.
- 🌐 LLM 서비스와 웹을 **백엔드부터 배포까지** 직접 연결해 본 경험이 있습니다.
- 🎓 **Education** — 한성대학교 컴퓨터공학과

---

## 📌 주요 프로젝트

### 🦾 Physical AI · Robotics

> 실제 협동로봇과 시뮬레이션에서 인식, 판단, 제어를 하나의 흐름으로 묶은 프로젝트입니다.

#### 🥞 [요정의 팬케이크 공방 — 협동로봇 팬케이크 공정 자동화](https://github.com/jinw00ch01/ROKEY7_FIRST_PROJECT)
협동로봇 한 대가 여러 도구를 스스로 바꿔 가며 반죽 배치부터 토핑까지 조리 공정을 수행합니다. 힘 제어와 컴플라이언스 제어로 무른 반죽을 다루고, 웹 키오스크와 관리자 대시보드에서 주문, 일시정지, 보호정지 복구까지 처리합니다.

`ROS 2 Humble` · `Python` · `Doosan M0609` · `Firebase` · `Force / Compliance Control`

#### 🥜 [음성 주문 견과류 Pick & Place 협동로봇 시스템](https://github.com/jinw00ch01/ROKEY7_SECOND_PROJECT)
말로 주문하면 협동로봇이 견과류를 종류별로 집어 컨베이어로 내보냅니다. 회전 박스(OBB) 검출로 파지 방향을 계산하고, 붙어 있는 알은 밀어서 떼며, 떨어뜨린 만큼은 다시 세어 보충합니다. 음성 대화 웹, 실시간 데이터베이스, 인식, 작업 관리, 로봇 제어, 컨베이어가 하나의 ROS 2 시스템으로 맞물려 동작합니다.

`ROS 2` · `YOLOv8-OBB` · `RealSense` · `Whisper` · `Supabase` · `React + Three.js`

#### 🪐 [SuperDOGE — 화성 자원 채취 로버 자율 임무 스택](https://github.com/jinw00ch01/SuperDOGE)
절차 생성된 화성 지형에서 로버 여러 대가 지도 없이 출발해 광물을 찾고, 로봇 팔로 집어 싣고, 기지로 돌아옵니다. 팀 프로젝트를 이어받아 혼자 개선하면서 시연용 임시방편을 센서 기반 지도 작성, 마찰만으로 드는 파지, 직접 구현한 PPO 강화학습 정책으로 바꿨고, 원본과 같은 조건에서 다시 측정해 개선을 확인했습니다.

↳ [원본 팀 프로젝트](https://github.com/sungyu-sung/a-2_isaac)

`ROS 2 Jazzy` · `NVIDIA Isaac Sim` · `PhysX` · `PyTorch (PPO)` · `YOLO`

#### 🤖 [ALFRED — 지하철 자율주행 에스코트 로봇](https://github.com/sungyu-sung/rokey_alfred)
지하철역에서 승객을 목적지까지 안내하는 다중 로봇 에스코트 시스템입니다. 층을 넘겨 이어받는 릴레이 에스코트, 보행 속도에 맞춘 주행, 위험 상황 감지 시 관리자 알림을 지원합니다. 순찰과 에스코트 주행, 이상 상황을 감지하는 비전, 로봇 상태에 따라 화면이 바뀌는 음성 키오스크, 관제 모니터 서버, ROS와 웹을 잇는 브릿지로 구성됩니다.

`ROS 2` · `Nav2 / AMCL` · `rosbridge` · `WebSocket` · `React + TypeScript` · `C++` · `Python`

#### 🎛️ [DR Pendant Studio — 로봇 티칭펜던트 UI 데모](https://github.com/jinw00ch01/robot-teaching-pendant-ui)
산업용 로봇 컨트롤러의 운전 흐름을 참고해 만든 티칭펜던트 UI입니다. 운전 모드 전환, 서보와 비상정지 인터록, 좌표계별 JOG 조작, I/O 모니터링, 프로그램 실행 흐름을 한 화면에서 다루며, 안전 조건에 따라 조작이 제한되도록 구현했습니다.

`C#` · `WinForms` · `Safety Interlock` · `JOG` · `Digital I/O`

#### 📐 [로봇소프트웨어개발기사 실기 — 파이썬 예제 쉬운 해설](https://github.com/jinw00ch01/robot-sw-practical-python)
실기 예제를 개념, 식, 손계산, 코드 해설 순서로 풀어 쓴 해설집입니다. 운동 프로파일, 좌표 변환, 순기구학과 역기구학, 자코비안, 쿼터니언을 직접 그린 그림과 흐름도로 정리했습니다.

`Python` · `Kinematics` · `Trajectory Planning` · `Jacobian` · `Quaternion`

**그 외** — [TurtleBot 경로 안내 로봇의 음성 키오스크 UI](https://github.com/junsu122/Rokey_turtlebot) · [TurtleBot4 미니 프로젝트의 이미지 수집 패키지](https://github.com/sungyu-sung/a2_mini)

### 🏆 AI 모델링 · 경진대회

> 영상, 이미지, 텍스트, 정형 데이터를 가리지 않고 문제를 정의하고, 검증을 설계하고, 제한된 자원 안에서 실험을 운영한 기록입니다.

#### 🚘 [DACON AFDA 챌린지 — 블랙박스 영상 고의사고 분석 AI](https://github.com/jinw00ch01/Dacon_AFDA_Challenge)
블랙박스 영상에서 재촬영 여부, 충돌과 끼어들기 시점, 자차의 주행 상태를 뽑아내는 추론 코드를 만들었습니다. 학습 모델과 움직임 기반 규칙을 조합했고, 제출 기회가 적은 조건에서 한 번에 하나씩 바꾸고 되돌리는 방식으로 점수를 끌어올렸습니다. AI 코딩 에이전트에 작업을 나눠 맡기고 방향과 제출을 판단했습니다.

`PyTorch` · `MViTv2` · `ResNet` · `Optical Flow` · `Offline Code Submission`

#### 🎞️ [DACON 인하 AI 챌린지 — 로봇 미래 행동 영상 생성 (월드 모델)](https://github.com/jinw00ch01/Dacon_RobotWorldModel_ActionVideo)
첫 프레임과 로봇 관절 행동이 주어지면 미래 영상을 생성하는 월드 모델 과제입니다. 노트북 GPU 한 대라는 제약 안에서 사전학습 영상 생성 모델을 행동 조건으로 미세조정했고, 역동역학 모델 기반 자체 채점기와 홀드아웃을 만들어 판정 기준을 미리 정해 둔 뒤 제출 후보를 가렸습니다.

`PyTorch` · `diffusers` · `Cosmos-Predict` · `LoRA` · `Inverse Dynamics Model`

#### 🔬 [합성 미세구조 이미지 경도 예측 해커톤](https://github.com/jinw00ch01/microstructure-hardness-prediction)
합성 미세구조 이미지 한 장에서 경도 값을 예측하는 회귀 과제입니다. 적은 학습 데이터와 노이즈가 심한 이미지라는 조건에서 특징 공학, 사전학습 임베딩, CNN, 앙상블을 병렬로 실험했고, 모든 모델이 같은 검증 규약을 따르게 해 믿을 수 있는 교차검증을 판단 기준으로 삼았습니다. 남은 오차의 원인까지 분석해 보고서로 정리했습니다.

`PyTorch` · `GBM` · `Pretrained Embeddings` · `CNN` · `Nested CV` · `Blending`

#### 🚢 [DACON 선박 식별 챌린지](https://github.com/jinw00ch01/vessel_identification_challenge)
입항 기록마다 공식 선박 카탈로그에서 같은 선박을 찾아 매칭하는 과제입니다. 한글 음차, 약어, 오탈자로 적힌 이름을 발음 키와 편집 거리로 검색해 후보를 모으고, 랭킹 모델로 이름, 톤수, 선종, 국적의 호환성을 채점했습니다. 제출 자체를 진단 도구로 써서 행 종류별 정확도를 역산했습니다.

`LightGBM LambdaRank` · `String Matching` · `Unicode Normalization` · `Group CV`

#### 📈 [뉴스·SNS 기반 간접 투자 인사이트 시스템](https://github.com/jinw00ch01/Stock_Emotional_Analysis)
뉴스와 영향력 있는 인물의 발언이 주가에 주는 영향을 읽어 내는 팀 프로젝트입니다. 뉴스와 트윗을 수집해 감정분석을 적용하고, 발생 시점 이후의 주가 변동과 묶어 학습 데이터를 만든 뒤 시계열 모델을 학습했습니다. 기업명을 입력하면 최신 뉴스의 감정과 조언을 보여 주는 웹 화면도 함께 만들었습니다.

`FinBERT` · `VADER` · `LSTM` · `yfinance` · `Finnhub API` · `Pandas`

#### 🕵️ [생성형 AI 텍스트 판별 챌린지](https://github.com/jinw00ch01/2025_SW_Centered_AI_Division)
문단이 사람이 쓴 글인지 생성형 AI가 쓴 글인지 판별하는 한국어 과제입니다. 학습 라벨은 글 전체에, 평가는 문단 단위에 붙는 차이를 문서와 문단의 계층 모델링으로 풀었고, 한국어 특화 특징과 트랜스포머·부스팅 앙상블을 구성했습니다.

`Transformers` · `RoBERTa` · `XGBoost` · `LightGBM` · `Korean NLP`

**그 외** — [숨은 글자 이미지 분류와 GPU 학습 파이프라인 최적화](https://github.com/jinw00ch01/hidden_letters_prediction)

### 🧠 AI 서비스 · 웹 풀스택

> LLM을 실제 서비스 흐름에 넣고, 백엔드와 프런트엔드, 데이터베이스, 배포까지 직접 연결한 프로젝트입니다.

#### 🌏 [Wind Road — AI 맞춤형 여행 일정 생성 플랫폼](https://github.com/jinw00ch01/TravelAIPlatform)
여행 스타일, 기간, 인원, 항공편과 숙소를 입력하면 AI가 실제 장소와 이동 시간을 고려한 일정을 만들어 주는 서버리스 플랫폼입니다. 항공편과 호텔 검색을 외부 API와 연동하고 지도에 일정을 시각화하며, 계정별로 일정을 저장합니다. 같은 백엔드를 쓰는 모바일 앱도 함께 개발했습니다.

[🎬 시연영상](https://youtu.be/RzQJm9uAX0c)

`React` · `Tailwind CSS` · `AWS Lambda` · `API Gateway` · `DynamoDB` · `Cognito` · `Gemini API` · `Amadeus` · `Mapbox`

#### 🚗 [BlackBox — 도로교통 규정 RAG 챗봇](https://github.com/jinw00ch01/BlackBox)
도로교통 규정을 물으면 검색한 근거와 함께 답하는 RAG 챗봇입니다. Knowledge Base 검색 결과와 LLM 응답을 함께 돌려주는 API를 만들고, API 서버를 서버리스 함수로 옮겼습니다.

`FastAPI` · `AWS Bedrock Knowledge Base` · `AWS Lambda` · `React` · `Tailwind CSS`

#### 📰 [Rokey News — 뉴스 요약·감성 분석 웹 서비스](https://github.com/jinw00ch01/ROKEY_news)
뉴스를 수집해 LLM으로 요약과 긍·부정 분석을 붙이고, 웹에서 검색하고 걸러 볼 수 있게 한 서비스입니다. 백엔드, 프런트엔드, DB 마이그레이션, CI/CD, 클라우드 배포까지 혼자 연결했습니다.

`FastAPI` · `SQLAlchemy` · `PostgreSQL` · `React + TypeScript` · `Gemini API` · `GitHub Actions` · `Render`

#### 🧸 [ReactionAI — 감정 일기 분석 AI](https://github.com/jinw00ch01/Reaction)
오늘의 감정을 일기로 쓰면 AI가 분석해 돌려주는 웹 서비스입니다. 회원가입과 토큰 기반 인증, 일기 작성과 기록 조회, LLM 응답 생성을 구현했습니다.

`React` · `Node.js` · `Express` · `SQLite` · `OpenAI API` · `JWT`

#### 🎓 [Py-SMS — 학생 관리 시스템](https://github.com/jinw00ch01/ROKEY_python_pro_miniproject_01)
학생, 과목, 수강, 성적을 관리하고 대시보드와 분석 API를 제공하는 시스템입니다. 커스텀 사용자 모델과 JWT 인증, 통계 API, 프런트엔드 화면, 배포 구성을 구현했습니다.

`Django REST Framework` · `Simple JWT` · `PostgreSQL` · `React + TypeScript` · `Render`

#### 📚 [도서관 관리 시스템](https://github.com/jinw00ch01/Library)
고객과 직원이 각자 쓰는 도서관 관리 시스템입니다. 도서 등록과 검색, 대출과 반납, 연체, 콘텐츠, 리뷰, 공급업체까지 여러 개체가 얽힌 관계형 데이터 모델을 설계하고 화면까지 구현했습니다.

`React` · `Ant Design` · `Node.js` · `Express` · `MySQL`

**그 외** — [Spring Boot · Spring Security · JPA 기반 역할별 상품 관리](https://github.com/jinw00ch01/WebFrameWork2_Final_Subject)

### 📓 학습 기록

- [MLbasic](https://github.com/jinw00ch01/MLbasic) — 머신러닝 기초: 분류 평가, 앙상블, 하이퍼파라미터 튜닝
- [DeepL01](https://github.com/jinw00ch01/DeepL01) — 딥러닝 기초: PyTorch, CNN, LSTM, 전이학습
- [DLCV](https://github.com/jinw00ch01/DLCV) — 컴퓨터 비전: 객체 검출과 인스턴스 분할 모델 계열

---

## 🛠️ Tech Stack

### 🦿 Robotics & Simulation
<p align="center">
  <img src="https://img.shields.io/badge/ROS_2-22314E?style=for-the-badge&logo=ros&logoColor=white" />
  <img src="https://img.shields.io/badge/Nav2-22314E?style=for-the-badge&logo=ros&logoColor=white" />
  <img src="https://img.shields.io/badge/NVIDIA_Isaac_Sim-76B900?style=for-the-badge&logo=nvidia&logoColor=white" />
  <img src="https://img.shields.io/badge/Doosan_M0609-0067AC?style=for-the-badge&logoColor=white" />
  <img src="https://img.shields.io/badge/Intel_RealSense-0071C5?style=for-the-badge&logo=intel&logoColor=white" />
  <img src="https://img.shields.io/badge/TurtleBot4-22314E?style=for-the-badge&logo=ros&logoColor=white" />
</p>

### 🧠 AI Models & APIs
<p align="center">
  <img src="https://img.shields.io/badge/YOLO-111F68?style=for-the-badge&logoColor=white" />
  <img src="https://img.shields.io/badge/Reinforcement_Learning_(PPO)-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" />
  <img src="https://img.shields.io/badge/Diffusion_%C2%B7_LoRA-7B61FF?style=for-the-badge&logoColor=white" />
  <img src="https://img.shields.io/badge/Whisper-000000?style=for-the-badge&logo=openai&logoColor=white" />
  <img src="https://img.shields.io/badge/Google_Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" />
  <img src="https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white" />
  <img src="https://img.shields.io/badge/Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" />
  <img src="https://img.shields.io/badge/AWS_Bedrock_%C2%B7_RAG-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white" />
  <img src="https://img.shields.io/badge/LightGBM_%C2%B7_XGBoost-2E8B57?style=for-the-badge&logoColor=white" />
</p>

### 💬 Languages
<p align="center">
  <img src="https://skillicons.dev/icons?i=py,cpp,cs,java,js,ts" height="48" />
</p>

### 🎨 Frontend
<p align="center">
  <img src="https://skillicons.dev/icons?i=react,vite,tailwind,html,css" height="48" />
</p>

### ⚙️ Backend & APIs
<p align="center">
  <img src="https://skillicons.dev/icons?i=nodejs,express,fastapi,django,spring" height="48" />
</p>

### 📊 AI / ML / Data
<p align="center">
  <img src="https://skillicons.dev/icons?i=pytorch,tensorflow,opencv,sklearn" height="48" />
</p>

### 🗄 Databases
<p align="center">
  <img src="https://skillicons.dev/icons?i=mysql,postgres,sqlite,dynamodb,supabase" height="48" />
</p>

### ☁️ Cloud / DevOps / Tools
<p align="center">
  <img src="https://skillicons.dev/icons?i=aws,firebase,docker,git,github,githubactions,linux,bash,vscode" height="48" />
</p>

---

## 🔥 Activity Graph
[![Activity Graph](https://github-readme-activity-graph.vercel.app/graph?username=jinw00ch01&theme=radical&bg_color=ffffff&color=6439F7&line=bd93f9&point=f8f8f2&area=true&hide_border=true)](#)

---

## 🐍 Contribution Snake
<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/jinw00ch01/jinw00ch01/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/jinw00ch01/jinw00ch01/output/github-contribution-grid-snake.svg" />
    <img alt="github contribution snake animation" src="https://raw.githubusercontent.com/jinw00ch01/jinw00ch01/output/github-contribution-grid-snake.svg" />
  </picture>
</div>

---

## 🔗 Links
- 🐙 [GitHub](https://github.com/jinw00ch01)
- 🎬 [Wind Road 시연영상](https://youtu.be/RzQJm9uAX0c)
<!-- 포트폴리오 사이트, LinkedIn 링크는 준비되면 scripts/build_readme.py에서 추가 -->

---

## 📬 Contact
📧 **Email**: herofactorycjw1998@gmail.com  
함께 배우고 만들어갈 협업이라면 언제든 환영합니다. Feel free to connect! 🙌

---

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=0:E34C26,10:DA5B0B,30:C6538C,75:3572A5,100:A371F7&height=40&section=footer&text=&fontSize=0" width="100%"/>
</p>
