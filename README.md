<img src="https://capsule-render.vercel.app/api?type=waving&color=0:E34C26,10:DA5B0B,30:C6538C,75:3572A5,100:A371F7&height=100&section=header&text=&fontSize=0" width="100%" />

<p align="center">
  <img src="https://github.com/jinw00ch01.png" width="160" alt="jinw00ch01" />
</p>

<h1 align="center">🤖 jinw00ch01 | Physical AI Engineer 🦾</h1>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&size=20&pause=1000&center=true&vCenter=true&width=700&lines=Physical+AI+Engineer;Robotics+%28ROS+2%29+%C3%97+AI;Embodied+AI+%C2%B7+Cobot+Control+%C2%B7+Reinforcement+Learning;AI+Modeling+%C2%B7+LLM+Services+%C2%B7+Full-Stack+Web;Doosan+ROKEY+Bootcamp" />
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=jinw00ch01&label=Profile%20views&color=0e75b6&style=flat" />
  <img src="https://img.shields.io/github/followers/jinw00ch01?label=Followers&style=social" />
  <img src="https://img.shields.io/github/stars/jinw00ch01?label=Stars&style=social" />
</p>

---

<p align="center">
  🌐 <b>English · 한국어 · 中文 · 日本語</b><br />
  <sub>Click a language to expand · 언어를 눌러 펼치세요 · 点击语言展开 · 言語をクリックして展開</sub>
</p>

<details open>
<summary><b>🌐 English</b></summary>

<h3 align="center"><i>"A Physical AI engineer who gives robots intelligence · Robotics × AI"</i></h3>

## 💖 About Me

- 🤖 I aim to be a **Physical AI engineer** who brings robotics and AI together.
- 🦾 Interests: **Robotics (ROS 2)** · **Collaborative robot control** · **Embodied AI** · **LLM and vision applications**
- 🔧 I build robot pipelines that run from **perception to decision to control**, along with the AI services that sit on top of them.
- 🚀 At the **Doosan Robotics ROKEY Bootcamp** I worked with Doosan collaborative robots, ROS 2, and AI-driven automation.
- 🏆 I regularly join **AI competitions** on video, image, text, and tabular data, where I practice modeling and running experiments.
- 🌐 I have built LLM services and web apps end to end, **from backend to deployment**.
- 🎓 **Education** — Computer Engineering, Hansung University

## 📌 Featured Projects

### 🦾 Physical AI · Robotics

> Projects that tie perception, decision, and control into one flow, on real collaborative robots and in simulation.

#### 🥞 [Fairy Pancake Workshop — pancake process automation with a collaborative robot](https://github.com/jinw00ch01/ROKEY7_FIRST_PROJECT)
A single collaborative robot swaps tools on its own and runs the cooking process from placing the dough to adding toppings. Force and compliance control handle the soft dough, and a web kiosk and admin dashboard cover ordering, pausing, and recovery from protective stops.

`ROS 2 Humble` · `Python` · `Doosan M0609` · `Firebase` · `Force / Compliance Control`

#### 🥜 [Voice-ordered nut pick and place with a collaborative robot](https://github.com/jinw00ch01/ROKEY7_SECOND_PROJECT)
You order by voice and the robot picks nuts by type and sends them out on a conveyor. Oriented bounding box detection gives the grasp direction, clustered nuts are pushed apart before picking, and dropped items are recounted and refilled. The voice web app, real-time database, perception, task management, robot control, and conveyor work together as one ROS 2 system.

`ROS 2` · `YOLOv8-OBB` · `RealSense` · `Whisper` · `Supabase` · `React + Three.js`

#### 🪐 [SuperDOGE — autonomous mission stack for Mars resource-collecting rovers](https://github.com/jinw00ch01/SuperDOGE)
On procedurally generated Mars terrain, several rovers start without a map, find minerals, pick them up with a robot arm, and return to base. I took over a team project and improved it on my own, replacing demo shortcuts with sensor-based mapping, friction-only grasping, and a PPO policy I implemented myself, then re-measured against the original under the same conditions.

↳ [Original team project](https://github.com/sungyu-sung/a-2_isaac)

`ROS 2 Jazzy` · `NVIDIA Isaac Sim` · `PhysX` · `PyTorch (PPO)` · `YOLO`

#### 🤖 [ALFRED — autonomous escort robot for subway stations](https://github.com/jinw00ch01/Rokey_4th_Alfred)
A multi-robot escort system that guides passengers to their destination inside a subway station. It supports relay escorts in which a different robot takes over at the elevator on each floor, driving that tracks the passenger with a marker and matches their walking pace, and emergency responses with staff alerts when a robot on patrol detects a fire, an injured person, or a hazardous object. It is made up of patrol and escort driving, hazard-detection vision built on a depth camera, a multilingual voice kiosk whose screens follow the robot state and which has a mode for visually impaired users, a monitoring dashboard with a 3D view that can also be reached from outside the site, and a bridge between ROS and the web.

↳ [Original team repository](https://github.com/sungyu-sung/rokey_alfred)

`ROS 2` · `Nav2 / AMCL` · `YOLO` · `ArUco` · `rosbridge` · `WebSocket` · `WebRTC` · `React + TypeScript` · `Flask` · `Supabase`

#### 🎛️ [DR Pendant Studio — robot teach pendant UI demo](https://github.com/jinw00ch01/robot-teaching-pendant-ui)
A teach pendant UI modeled on the operating flow of industrial robot controllers. One screen covers operation mode switching, servo and emergency-stop interlocks, jogging by coordinate frame, I/O monitoring, and program execution, and controls are restricted according to the safety state.

`C#` · `WinForms` · `Safety Interlock` · `JOG` · `Digital I/O`

#### 📐 [Robot Software Developer practical exam — Python examples explained](https://github.com/jinw00ch01/robot-sw-practical-python)
A study guide that walks through the practical exam examples in the order of concept, equations, hand calculation, and code. It covers motion profiles, coordinate transforms, forward and inverse kinematics, the Jacobian, and quaternions, with figures and flowcharts I drew myself.

`Python` · `Kinematics` · `Trajectory Planning` · `Jacobian` · `Quaternion`

**Also** — [Voice kiosk UI for a TurtleBot guide robot](https://github.com/junsu122/Rokey_turtlebot) · [Image capture package for a TurtleBot4 mini project](https://github.com/sungyu-sung/a2_mini)

### 🏆 AI Modeling · Competitions

> Records of defining problems, designing validation, and running experiments under tight resources, across video, image, text, and tabular data.

#### 🚘 [DACON AFDA Challenge — AI for analyzing staged accidents in dashcam video](https://github.com/jinw00ch01/Dacon_AFDA_Challenge)
I built inference code that extracts whether a dashcam video was re-recorded, when the collision and cut-in happened, and how the ego vehicle was driving. It combines trained models with motion-based rules, and with few submissions available I raised the score by changing one thing at a time and rolling back regressions. I delegated the work to AI coding agents and made the calls on direction and submissions.

`PyTorch` · `MViTv2` · `ResNet` · `Optical Flow` · `Offline Code Submission`

#### 🎞️ [DACON Inha AI Challenge — generating future robot action video (world model)](https://github.com/jinw00ch01/Dacon_RobotWorldModel_ActionVideo)
A world model task: given the first frame and the robot joint actions, generate the future video. Within the limits of a single laptop GPU, I fine-tuned a pretrained video generation model with action conditioning, and built a holdout set and my own scorer based on an inverse dynamics model so that submission candidates were judged against criteria fixed in advance.

`PyTorch` · `diffusers` · `Cosmos-Predict` · `LoRA` · `Inverse Dynamics Model`

#### 🔬 [Hardness prediction from synthetic microstructure images (hackathon)](https://github.com/jinw00ch01/microstructure-hardness-prediction)
A regression task that predicts hardness from a single synthetic microstructure image. With little training data and heavily noisy images, I ran feature engineering, pretrained embeddings, CNNs, and ensembles in parallel, kept every model on the same validation protocol, and used trustworthy cross-validation as the basis for decisions. I also analyzed where the remaining error comes from and wrote it up as a report.

`PyTorch` · `GBM` · `Pretrained Embeddings` · `CNN` · `Nested CV` · `Blending`

#### 🚢 [DACON Vessel Identification Challenge](https://github.com/jinw00ch01/vessel_identification_challenge)
A task that matches each port entry record to the same vessel in an official catalog. Names written as Korean transliterations, abbreviations, or with typos are searched by phonetic keys and edit distance to gather candidates, and a ranking model scores the compatibility of name, tonnage, vessel type, and flag. I also used submissions as a diagnostic tool to back out accuracy by record type.

`LightGBM LambdaRank` · `String Matching` · `Unicode Normalization` · `Group CV`

#### 📈 [News and social media driven investment insight system](https://github.com/jinw00ch01/Stock_Emotional_Analysis)
A team project that reads how news and statements by influential figures move stock prices. We collected news and tweets, applied sentiment analysis, linked each item to the price movement that followed to build training data, and trained a time-series model. It also includes a web page that shows the sentiment of the latest news and advice for a company you enter.

`FinBERT` · `VADER` · `LSTM` · `yfinance` · `Finnhub API` · `Pandas`

#### 🕵️ [Generative AI text detection challenge](https://github.com/jinw00ch01/2025_SW_Centered_AI_Division)
A Korean-language task that decides whether a paragraph was written by a person or by generative AI. Training labels exist only for whole documents while evaluation is per paragraph, so I addressed the gap with hierarchical document and paragraph modeling, plus Korean-specific features and an ensemble of transformers and boosting models.

`Transformers` · `RoBERTa` · `XGBoost` · `LightGBM` · `Korean NLP`

**Also** — [Hidden letter image classification and GPU training pipeline tuning](https://github.com/jinw00ch01/hidden_letters_prediction)

### 🧠 AI Services · Full-Stack Web

> Projects that put LLMs into a real service flow and connect backend, frontend, database, and deployment end to end.

#### 🌏 [Wind Road — AI-powered personalized travel itinerary platform](https://github.com/jinw00ch01/TravelAIPlatform)
A serverless platform where you enter your travel style, dates, party size, flights, and lodging, and AI builds an itinerary that accounts for real places and travel time. Flight and hotel search are integrated through external APIs, itineraries are drawn on a map, and plans are saved per account. A mobile app that shares the same backend was developed alongside it.

[🎬 Demo video](https://youtu.be/RzQJm9uAX0c)

`React` · `Tailwind CSS` · `AWS Lambda` · `API Gateway` · `DynamoDB` · `Cognito` · `Gemini API` · `Amadeus` · `Mapbox`

#### 🚗 [BlackBox — RAG chatbot for road traffic regulations](https://github.com/jinw00ch01/BlackBox)
A RAG chatbot that answers questions about road traffic regulations together with the retrieved sources. The API returns Knowledge Base search results alongside the LLM answer, and the API server was moved to a serverless function.

`FastAPI` · `AWS Bedrock Knowledge Base` · `AWS Lambda` · `React` · `Tailwind CSS`

#### 📰 [Rokey News — news summary and sentiment analysis web service](https://github.com/jinw00ch01/ROKEY_news)
A service that collects news, adds LLM summaries and positive or negative sentiment, and lets you search and filter on the web. I connected the backend, frontend, database migrations, CI/CD, and cloud deployment on my own.

`FastAPI` · `SQLAlchemy` · `PostgreSQL` · `React + TypeScript` · `Gemini API` · `GitHub Actions` · `Render`

#### 🧸 [ReactionAI — AI that analyzes an emotion diary](https://github.com/jinw00ch01/Reaction)
A web service where you write about the day's feelings and AI returns an analysis. It covers sign-up and token-based authentication, diary writing and history, and LLM response generation.

`React` · `Node.js` · `Express` · `SQLite` · `OpenAI API` · `JWT`

#### 🎓 [Py-SMS — student management system](https://github.com/jinw00ch01/ROKEY_python_pro_miniproject_01)
A system that manages students, courses, enrollments, and grades, and provides a dashboard and analytics APIs. I implemented a custom user model with JWT authentication, the statistics APIs, the frontend, and the deployment setup.

`Django REST Framework` · `Simple JWT` · `PostgreSQL` · `React + TypeScript` · `Render`

#### 📚 [Library management system](https://github.com/jinw00ch01/Library)
A library management system used by both patrons and staff. I designed a relational data model that spans books, loans and returns, overdue items, content, reviews, and suppliers, and built it through to the screens.

`React` · `Ant Design` · `Node.js` · `Express` · `MySQL`

**Also** — [Role-based product management with Spring Boot, Spring Security, and JPA](https://github.com/jinw00ch01/WebFrameWork2_Final_Subject)

### 📓 Study Notes

- [MLbasic](https://github.com/jinw00ch01/MLbasic) — Machine learning basics: classification metrics, ensembles, hyperparameter tuning
- [DeepL01](https://github.com/jinw00ch01/DeepL01) — Deep learning basics: PyTorch, CNN, LSTM, transfer learning
- [DLCV](https://github.com/jinw00ch01/DLCV) — Computer vision: object detection and instance segmentation model families

</details>

<details>
<summary><b>🌐 한국어</b></summary>

<h3 align="center"><i>"로봇에 지능을 입히는 Physical AI 공학자 · Robotics × AI"</i></h3>

## 💖 About Me

- 🤖 로봇과 AI를 결합하는 **Physical AI 공학자**를 지향합니다.
- 🦾 관심 분야: **로보틱스(ROS 2)** · **협동로봇 제어** · **Embodied AI** · **LLM · Vision 응용**
- 🔧 **인식(Perception) → 판단 → 제어**로 이어지는 로봇 파이프라인과, 그 위에 올라가는 AI 서비스를 함께 만듭니다.
- 🚀 **두산로보틱스 ROKEY 부트캠프**에서 Doosan 협동로봇 · ROS 2 · AI 기반 자동화를 다뤘습니다.
- 🏆 영상·이미지·텍스트·정형 데이터를 다루는 **AI 경진대회**에 꾸준히 참가하며 모델링과 실험 운영을 익혔습니다.
- 🌐 LLM 서비스와 웹을 **백엔드부터 배포까지** 직접 연결해 본 경험이 있습니다.
- 🎓 **Education** — 한성대학교 컴퓨터공학과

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

#### 🤖 [ALFRED — 지하철 자율주행 에스코트 로봇](https://github.com/jinw00ch01/Rokey_4th_Alfred)
지하철역에서 승객을 목적지까지 안내하는 다중 로봇 에스코트 시스템입니다. 층마다 다른 로봇이 엘리베이터에서 이어받는 릴레이 에스코트, 마커로 승객을 추적해 걸음 속도에 맞추는 주행, 순찰 중 화재·부상자·위험물을 감지했을 때의 비상 대응과 관리자 알림을 지원합니다. 순찰과 에스코트 주행, 깊이 카메라 기반 이상 감지 비전, 로봇 상태가 화면을 주도하고 시각장애인 모드를 갖춘 다국어 음성 키오스크, 현장 밖에서도 볼 수 있는 관제 대시보드와 3D 관제 화면, ROS와 웹을 잇는 브릿지로 구성됩니다.

↳ [원본 팀 저장소](https://github.com/sungyu-sung/rokey_alfred)

`ROS 2` · `Nav2 / AMCL` · `YOLO` · `ArUco` · `rosbridge` · `WebSocket` · `WebRTC` · `React + TypeScript` · `Flask` · `Supabase`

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

</details>

<details>
<summary><b>🌐 中文</b></summary>

<h3 align="center"><i>"为机器人赋予智能的 Physical AI 工程师 · Robotics × AI"</i></h3>

## 💖 关于我

- 🤖 目标是成为融合机器人与 AI 的 **Physical AI 工程师**。
- 🦾 关注领域：**机器人学（ROS 2）** · **协作机器人控制** · **Embodied AI** · **LLM 与视觉应用**
- 🔧 搭建从**感知（Perception）→ 决策 → 控制**的机器人流水线，以及运行在其之上的 AI 服务。
- 🚀 在**斗山机器人 ROKEY 训练营**中实践了 Doosan 协作机器人、ROS 2 和基于 AI 的自动化。
- 🏆 持续参加涉及视频、图像、文本和表格数据的 **AI 竞赛**，积累建模与实验管理经验。
- 🌐 有独立完成 LLM 服务和 Web 应用**从后端到部署**全流程的经验。
- 🎓 **Education** — 汉城大学 计算机工程系

## 📌 主要项目

### 🦾 Physical AI · 机器人

> 在真实协作机器人和仿真环境中，将感知、决策与控制串成一条完整流程的项目。

#### 🥞 [精灵松饼工坊 — 协作机器人松饼工序自动化](https://github.com/jinw00ch01/ROKEY7_FIRST_PROJECT)
一台协作机器人自行更换多种工具，完成从放置面团到撒配料的烹饪工序。通过力控制和柔顺控制处理柔软的面团，并在网页自助终端和管理后台完成下单、暂停以及保护性停止后的恢复。

`ROS 2 Humble` · `Python` · `Doosan M0609` · `Firebase` · `Force / Compliance Control`

#### 🥜 [语音下单的坚果 Pick & Place 协作机器人系统](https://github.com/jinw00ch01/ROKEY7_SECOND_PROJECT)
用语音下单后，协作机器人按种类抓取坚果并送上传送带。通过旋转框（OBB）检测计算抓取方向，对粘在一起的坚果先推开再抓取，并重新计数补足掉落的数量。语音对话网页、实时数据库、感知、任务管理、机器人控制和传送带作为一个 ROS 2 系统协同工作。

`ROS 2` · `YOLOv8-OBB` · `RealSense` · `Whisper` · `Supabase` · `React + Three.js`

#### 🪐 [SuperDOGE — 火星资源采集探测车自主任务栈](https://github.com/jinw00ch01/SuperDOGE)
在程序化生成的火星地形上，多台探测车在没有地图的情况下出发，寻找矿物，用机械臂抓取装载并返回基地。我接手团队项目后独立改进，把演示用的临时方案替换为基于传感器的建图、仅靠摩擦力的抓取以及自己实现的 PPO 强化学习策略，并在与原版相同的条件下重新测量以确认改进效果。

↳ [原团队项目](https://github.com/sungyu-sung/a-2_isaac)

`ROS 2 Jazzy` · `NVIDIA Isaac Sim` · `PhysX` · `PyTorch (PPO)` · `YOLO`

#### 🤖 [ALFRED — 地铁站自主引导护送机器人](https://github.com/jinw00ch01/Rokey_4th_Alfred)
在地铁站内把乘客引导到目的地的多机器人护送系统。支持每层由不同机器人在电梯处交接的接力护送、通过标记跟踪乘客并配合其步行速度的行驶，以及巡逻中检测到火灾、伤员或危险物时的应急响应与管理员通知。系统由巡逻与护送行驶、基于深度相机的异常检测视觉模块、由机器人状态驱动画面并带有视障模式的多语言语音自助终端、可从现场之外访问并带有 3D 视图的监控后台，以及连接 ROS 与 Web 的桥接模块组成。

↳ [原团队仓库](https://github.com/sungyu-sung/rokey_alfred)

`ROS 2` · `Nav2 / AMCL` · `YOLO` · `ArUco` · `rosbridge` · `WebSocket` · `WebRTC` · `React + TypeScript` · `Flask` · `Supabase`

#### 🎛️ [DR Pendant Studio — 机器人示教器 UI 演示](https://github.com/jinw00ch01/robot-teaching-pendant-ui)
参考工业机器人控制器的操作流程制作的示教器界面。在一个画面中完成运行模式切换、伺服与急停互锁、按坐标系的 JOG 操作、I/O 监控和程序执行流程，并根据安全条件限制操作。

`C#` · `WinForms` · `Safety Interlock` · `JOG` · `Digital I/O`

#### 📐 [机器人软件开发技师实操考试 — Python 例题详解](https://github.com/jinw00ch01/robot-sw-practical-python)
按照概念、公式、手算、代码讲解的顺序拆解实操例题的讲解集。用自己绘制的图和流程图整理了运动曲线、坐标变换、正逆运动学、雅可比矩阵和四元数。

`Python` · `Kinematics` · `Trajectory Planning` · `Jacobian` · `Quaternion`

**其他** — [TurtleBot 路线引导机器人的语音自助终端 UI](https://github.com/junsu122/Rokey_turtlebot) · [TurtleBot4 小型项目的图像采集功能包](https://github.com/sungyu-sung/a2_mini)

### 🏆 AI 建模 · 竞赛

> 涵盖视频、图像、文本和表格数据，记录了如何定义问题、设计验证并在有限资源下管理实验。

#### 🚘 [DACON AFDA 挑战赛 — 行车记录仪视频蓄意事故分析 AI](https://github.com/jinw00ch01/Dacon_AFDA_Challenge)
编写推理代码，从行车记录仪视频中判断是否为翻拍、碰撞与加塞的时间点以及本车的行驶状态。结合训练模型与基于运动的规则，在提交次数有限的条件下，以每次只改一处、变差就回退的方式提升分数。我把工作分配给 AI 编码代理，并负责方向和提交的判断。

`PyTorch` · `MViTv2` · `ResNet` · `Optical Flow` · `Offline Code Submission`

#### 🎞️ [DACON 仁荷 AI 挑战赛 — 机器人未来动作视频生成（世界模型）](https://github.com/jinw00ch01/Dacon_RobotWorldModel_ActionVideo)
给定首帧和机器人关节动作来生成未来视频的世界模型任务。在只有一台笔记本 GPU 的限制下，对预训练视频生成模型进行动作条件微调，并构建了基于逆动力学模型的自评分器和留出集，事先定好判定标准再筛选提交候选。

`PyTorch` · `diffusers` · `Cosmos-Predict` · `LoRA` · `Inverse Dynamics Model`

#### 🔬 [合成微观组织图像硬度预测黑客松](https://github.com/jinw00ch01/microstructure-hardness-prediction)
从单张合成微观组织图像预测硬度值的回归任务。在训练数据少、图像噪声大的条件下，并行尝试特征工程、预训练嵌入、CNN 和集成，让所有模型遵循同一套验证规范，并以可信的交叉验证作为判断依据。还分析了剩余误差的来源并整理成报告。

`PyTorch` · `GBM` · `Pretrained Embeddings` · `CNN` · `Nested CV` · `Blending`

#### 🚢 [DACON 船舶识别挑战赛](https://github.com/jinw00ch01/vessel_identification_challenge)
为每条入港记录在官方船舶目录中找到同一艘船的匹配任务。针对以韩文音译、缩写或带错别字书写的船名，用发音键和编辑距离检索候选，再用排序模型对船名、吨位、船种和国籍的匹配程度打分。还把提交本身当作诊断工具，反推出各类记录的准确率。

`LightGBM LambdaRank` · `String Matching` · `Unicode Normalization` · `Group CV`

#### 📈 [基于新闻与社交媒体的间接投资洞察系统](https://github.com/jinw00ch01/Stock_Emotional_Analysis)
解读新闻和有影响力人物的言论对股价影响的团队项目。采集新闻和推文并进行情感分析，将其与发布之后的股价变动关联起来构建训练数据，再训练时间序列模型。还制作了输入公司名称即可查看最新新闻情感与建议的网页。

`FinBERT` · `VADER` · `LSTM` · `yfinance` · `Finnhub API` · `Pandas`

#### 🕵️ [生成式 AI 文本判别挑战赛](https://github.com/jinw00ch01/2025_SW_Centered_AI_Division)
判别一段文字出自人类还是生成式 AI 的韩语任务。训练标签只标在整篇文章上，而评测以段落为单位，我用文档与段落的层次建模来解决这一差异，并构建了韩语特有特征以及 Transformer 与提升树的集成。

`Transformers` · `RoBERTa` · `XGBoost` · `LightGBM` · `Korean NLP`

**其他** — [隐藏字母图像分类与 GPU 训练流水线优化](https://github.com/jinw00ch01/hidden_letters_prediction)

### 🧠 AI 服务 · 全栈 Web

> 把 LLM 接入真实的服务流程，并亲手打通后端、前端、数据库直至部署的项目。

#### 🌏 [Wind Road — AI 定制旅行行程生成平台](https://github.com/jinw00ch01/TravelAIPlatform)
输入旅行风格、时间、人数、航班和住宿后，由 AI 生成考虑真实地点与移动时间的行程的无服务器平台。通过外部 API 对接航班和酒店搜索，在地图上可视化行程，并按账号保存。同时还开发了使用同一后端的移动应用。

[🎬 演示视频](https://youtu.be/RzQJm9uAX0c)

`React` · `Tailwind CSS` · `AWS Lambda` · `API Gateway` · `DynamoDB` · `Cognito` · `Gemini API` · `Amadeus` · `Mapbox`

#### 🚗 [BlackBox — 道路交通法规 RAG 聊天机器人](https://github.com/jinw00ch01/BlackBox)
询问道路交通法规时，会连同检索到的依据一起作答的 RAG 聊天机器人。API 会同时返回 Knowledge Base 检索结果和 LLM 回答，API 服务器已迁移为无服务器函数。

`FastAPI` · `AWS Bedrock Knowledge Base` · `AWS Lambda` · `React` · `Tailwind CSS`

#### 📰 [Rokey News — 新闻摘要与情感分析 Web 服务](https://github.com/jinw00ch01/ROKEY_news)
采集新闻后用 LLM 生成摘要和正负面分析，并可在网页上搜索和筛选的服务。后端、前端、数据库迁移、CI/CD 和云端部署均由我独立完成。

`FastAPI` · `SQLAlchemy` · `PostgreSQL` · `React + TypeScript` · `Gemini API` · `GitHub Actions` · `Render`

#### 🧸 [ReactionAI — 情绪日记分析 AI](https://github.com/jinw00ch01/Reaction)
把当天的情绪写成日记后由 AI 进行分析并反馈的 Web 服务。实现了注册与基于令牌的认证、日记撰写与历史查看，以及 LLM 回复生成。

`React` · `Node.js` · `Express` · `SQLite` · `OpenAI API` · `JWT`

#### 🎓 [Py-SMS — 学生管理系统](https://github.com/jinw00ch01/ROKEY_python_pro_miniproject_01)
管理学生、课程、选课和成绩，并提供仪表盘和分析 API 的系统。实现了自定义用户模型与 JWT 认证、统计 API、前端界面和部署配置。

`Django REST Framework` · `Simple JWT` · `PostgreSQL` · `React + TypeScript` · `Render`

#### 📚 [图书馆管理系统](https://github.com/jinw00ch01/Library)
供读者和工作人员分别使用的图书馆管理系统。设计了涵盖图书登记与检索、借还、逾期、内容、评论和供应商等多个实体的关系型数据模型，并实现到界面。

`React` · `Ant Design` · `Node.js` · `Express` · `MySQL`

**其他** — [基于 Spring Boot、Spring Security 和 JPA 的按角色商品管理](https://github.com/jinw00ch01/WebFrameWork2_Final_Subject)

### 📓 学习记录

- [MLbasic](https://github.com/jinw00ch01/MLbasic) — 机器学习基础：分类评估、集成、超参数调优
- [DeepL01](https://github.com/jinw00ch01/DeepL01) — 深度学习基础：PyTorch、CNN、LSTM、迁移学习
- [DLCV](https://github.com/jinw00ch01/DLCV) — 计算机视觉：目标检测与实例分割模型系列

</details>

<details>
<summary><b>🌐 日本語</b></summary>

<h3 align="center"><i>"ロボットに知能を与える Physical AI エンジニア · Robotics × AI"</i></h3>

## 💖 自己紹介

- 🤖 ロボットと AI を結びつける **Physical AI エンジニア**を目指しています。
- 🦾 関心分野：**ロボティクス（ROS 2）** · **協働ロボット制御** · **Embodied AI** · **LLM・ビジョン応用**
- 🔧 **認識（Perception）→ 判断 → 制御**とつながるロボットパイプラインと、その上で動く AI サービスを作っています。
- 🚀 **斗山ロボティクス ROKEY ブートキャンプ**で、Doosan 協働ロボット、ROS 2、AI による自動化に取り組みました。
- 🏆 動画・画像・テキスト・表形式データを扱う **AI コンペ**に継続して参加し、モデリングと実験運用を身につけました。
- 🌐 LLM サービスと Web アプリを**バックエンドからデプロイまで**一人でつないだ経験があります。
- 🎓 **Education** — 漢城大学 コンピュータ工学科

## 📌 主なプロジェクト

### 🦾 Physical AI · ロボティクス

> 実機の協働ロボットとシミュレーションで、認識・判断・制御を一つの流れにまとめたプロジェクトです。

#### 🥞 [妖精のパンケーキ工房 — 協働ロボットによるパンケーキ工程の自動化](https://github.com/jinw00ch01/ROKEY7_FIRST_PROJECT)
一台の協働ロボットが複数のツールを自分で持ち替えながら、生地の配置からトッピングまでの調理工程を行います。力制御とコンプライアンス制御で柔らかい生地を扱い、Web キオスクと管理者ダッシュボードから注文、一時停止、保護停止からの復帰まで操作できます。

`ROS 2 Humble` · `Python` · `Doosan M0609` · `Firebase` · `Force / Compliance Control`

#### 🥜 [音声注文によるナッツ Pick & Place 協働ロボットシステム](https://github.com/jinw00ch01/ROKEY7_SECOND_PROJECT)
声で注文すると、協働ロボットがナッツを種類ごとにつまんでコンベヤへ送り出します。回転ボックス（OBB）検出で把持方向を計算し、くっついた粒は押して離し、落とした分は数え直して補充します。音声対話の Web、リアルタイムデータベース、認識、タスク管理、ロボット制御、コンベヤが一つの ROS 2 システムとして連動します。

`ROS 2` · `YOLOv8-OBB` · `RealSense` · `Whisper` · `Supabase` · `React + Three.js`

#### 🪐 [SuperDOGE — 火星資源採取ローバーの自律ミッションスタック](https://github.com/jinw00ch01/SuperDOGE)
手続き生成された火星の地形で、複数のローバーが地図なしで出発し、鉱物を探してロボットアームでつかんで積み込み、基地へ戻ります。チームプロジェクトを引き継いで一人で改良し、デモ用の間に合わせをセンサーによる地図作成、摩擦だけで持ち上げる把持、自作の PPO 強化学習ポリシーに置き換え、元と同じ条件で測り直して改善を確認しました。

↳ [元のチームプロジェクト](https://github.com/sungyu-sung/a-2_isaac)

`ROS 2 Jazzy` · `NVIDIA Isaac Sim` · `PhysX` · `PyTorch (PPO)` · `YOLO`

#### 🤖 [ALFRED — 地下鉄駅の自律走行エスコートロボット](https://github.com/jinw00ch01/Rokey_4th_Alfred)
地下鉄駅で乗客を目的地まで案内するマルチロボットのエスコートシステムです。フロアごとに別のロボットがエレベーターで引き継ぐリレーエスコート、マーカーで乗客を追跡して歩く速さに合わせる走行、巡回中に火災・負傷者・危険物を検知したときの緊急対応と管理者への通知に対応します。巡回とエスコートの走行、深度カメラを使った異常検知ビジョン、ロボットの状態が画面を主導し視覚障害者モードも備えた多言語の音声キオスク、現場の外からも見られる 3D ビュー付きの監視ダッシュボード、ROS と Web をつなぐブリッジで構成されています。

↳ [元のチームリポジトリ](https://github.com/sungyu-sung/rokey_alfred)

`ROS 2` · `Nav2 / AMCL` · `YOLO` · `ArUco` · `rosbridge` · `WebSocket` · `WebRTC` · `React + TypeScript` · `Flask` · `Supabase`

#### 🎛️ [DR Pendant Studio — ロボットティーチングペンダント UI デモ](https://github.com/jinw00ch01/robot-teaching-pendant-ui)
産業用ロボットコントローラーの運転フローを参考に作ったティーチングペンダント UI です。運転モードの切り替え、サーボと非常停止のインターロック、座標系ごとの JOG 操作、I/O モニタリング、プログラム実行の流れを一画面で扱い、安全条件に応じて操作が制限されるようにしました。

`C#` · `WinForms` · `Safety Interlock` · `JOG` · `Digital I/O`

#### 📐 [ロボットソフトウェア開発技士 実技 — Python 例題のやさしい解説](https://github.com/jinw00ch01/robot-sw-practical-python)
実技の例題を、概念・式・手計算・コード解説の順にかみ砕いた解説集です。運動プロファイル、座標変換、順運動学と逆運動学、ヤコビアン、クォータニオンを、自作の図とフローチャートでまとめました。

`Python` · `Kinematics` · `Trajectory Planning` · `Jacobian` · `Quaternion`

**そのほか** — [TurtleBot 経路案内ロボットの音声キオスク UI](https://github.com/junsu122/Rokey_turtlebot) · [TurtleBot4 ミニプロジェクトの画像収集パッケージ](https://github.com/sungyu-sung/a2_mini)

### 🏆 AI モデリング · コンペ

> 動画・画像・テキスト・表形式データを問わず、問題を定義し、検証を設計し、限られたリソースで実験を運用した記録です。

#### 🚘 [DACON AFDA チャレンジ — ドライブレコーダー映像の故意事故分析 AI](https://github.com/jinw00ch01/Dacon_AFDA_Challenge)
ドライブレコーダー映像から、再撮影かどうか、衝突と割り込みの時点、自車の走行状態を取り出す推論コードを作りました。学習モデルと動きに基づくルールを組み合わせ、提出回数が少ない条件のなかで、一度に一つだけ変えて悪化したら戻す進め方でスコアを伸ばしました。AI コーディングエージェントに作業を分担させ、方針と提出を判断しました。

`PyTorch` · `MViTv2` · `ResNet` · `Optical Flow` · `Offline Code Submission`

#### 🎞️ [DACON 仁荷 AI チャレンジ — ロボットの未来行動動画生成（ワールドモデル）](https://github.com/jinw00ch01/Dacon_RobotWorldModel_ActionVideo)
最初のフレームとロボットの関節行動から未来の動画を生成するワールドモデルの課題です。ノート PC の GPU 一台という制約のなかで、事前学習済みの動画生成モデルを行動条件付きでファインチューニングし、逆動力学モデルによる自前の採点器とホールドアウトを作って、あらかじめ決めた判定基準で提出候補を選びました。

`PyTorch` · `diffusers` · `Cosmos-Predict` · `LoRA` · `Inverse Dynamics Model`

#### 🔬 [合成微細組織画像の硬さ予測ハッカソン](https://github.com/jinw00ch01/microstructure-hardness-prediction)
合成された微細組織画像一枚から硬さを予測する回帰課題です。学習データが少なくノイズの強い画像という条件で、特徴量設計、事前学習埋め込み、CNN、アンサンブルを並行して試し、すべてのモデルを同じ検証ルールに従わせて、信頼できる交差検証を判断基準にしました。残った誤差の原因まで分析してレポートにまとめています。

`PyTorch` · `GBM` · `Pretrained Embeddings` · `CNN` · `Nested CV` · `Blending`

#### 🚢 [DACON 船舶識別チャレンジ](https://github.com/jinw00ch01/vessel_identification_challenge)
入港記録ごとに、公式の船舶カタログから同じ船を探して対応づける課題です。ハングルの音写、略語、誤字で書かれた船名を発音キーと編集距離で検索して候補を集め、ランキングモデルで船名・トン数・船種・国籍の整合性を採点しました。提出そのものを診断ツールとして使い、行の種類ごとの正解率を逆算しました。

`LightGBM LambdaRank` · `String Matching` · `Unicode Normalization` · `Group CV`

#### 📈 [ニュース・SNS に基づく間接投資インサイトシステム](https://github.com/jinw00ch01/Stock_Emotional_Analysis)
ニュースや影響力のある人物の発言が株価に与える影響を読み取るチームプロジェクトです。ニュースとツイートを集めて感情分析を行い、発生後の株価変動と結びつけて学習データを作り、時系列モデルを学習しました。企業名を入力すると最新ニュースの感情と助言を表示する Web 画面も作りました。

`FinBERT` · `VADER` · `LSTM` · `yfinance` · `Finnhub API` · `Pandas`

#### 🕵️ [生成 AI テキスト判別チャレンジ](https://github.com/jinw00ch01/2025_SW_Centered_AI_Division)
段落が人の書いた文章か生成 AI の書いた文章かを判別する韓国語の課題です。学習ラベルは文章全体に、評価は段落単位に付くという違いを、文書と段落の階層モデリングで解き、韓国語に特化した特徴量とトランスフォーマー・ブースティングのアンサンブルを組みました。

`Transformers` · `RoBERTa` · `XGBoost` · `LightGBM` · `Korean NLP`

**そのほか** — [隠れ文字の画像分類と GPU 学習パイプラインの最適化](https://github.com/jinw00ch01/hidden_letters_prediction)

### 🧠 AI サービス · フルスタック Web

> LLM を実際のサービスの流れに組み込み、バックエンド、フロントエンド、データベース、デプロイまで自分でつないだプロジェクトです。

#### 🌏 [Wind Road — AI によるオーダーメイド旅行日程生成プラットフォーム](https://github.com/jinw00ch01/TravelAIPlatform)
旅行のスタイル、期間、人数、航空便、宿を入力すると、AI が実在の場所と移動時間を考慮した日程を作るサーバーレスのプラットフォームです。航空便とホテルの検索を外部 API と連携し、地図上に日程を表示して、アカウントごとに保存します。同じバックエンドを使うモバイルアプリも合わせて開発しました。

[🎬 デモ動画](https://youtu.be/RzQJm9uAX0c)

`React` · `Tailwind CSS` · `AWS Lambda` · `API Gateway` · `DynamoDB` · `Cognito` · `Gemini API` · `Amadeus` · `Mapbox`

#### 🚗 [BlackBox — 道路交通規定の RAG チャットボット](https://github.com/jinw00ch01/BlackBox)
道路交通の規定について尋ねると、検索した根拠と一緒に答える RAG チャットボットです。Knowledge Base の検索結果と LLM の回答をまとめて返す API を作り、API サーバーをサーバーレス関数へ移しました。

`FastAPI` · `AWS Bedrock Knowledge Base` · `AWS Lambda` · `React` · `Tailwind CSS`

#### 📰 [Rokey News — ニュース要約・感情分析 Web サービス](https://github.com/jinw00ch01/ROKEY_news)
ニュースを集めて LLM で要約とポジティブ・ネガティブ分析を付け、Web 上で検索と絞り込みができるサービスです。バックエンド、フロントエンド、DB マイグレーション、CI/CD、クラウドへのデプロイまで一人でつなぎました。

`FastAPI` · `SQLAlchemy` · `PostgreSQL` · `React + TypeScript` · `Gemini API` · `GitHub Actions` · `Render`

#### 🧸 [ReactionAI — 感情日記を分析する AI](https://github.com/jinw00ch01/Reaction)
その日の気持ちを日記に書くと AI が分析して返してくれる Web サービスです。会員登録とトークンによる認証、日記の作成と履歴の閲覧、LLM の応答生成を実装しました。

`React` · `Node.js` · `Express` · `SQLite` · `OpenAI API` · `JWT`

#### 🎓 [Py-SMS — 学生管理システム](https://github.com/jinw00ch01/ROKEY_python_pro_miniproject_01)
学生、科目、履修、成績を管理し、ダッシュボードと分析 API を提供するシステムです。カスタムユーザーモデルと JWT 認証、統計 API、フロントエンド画面、デプロイ構成を実装しました。

`Django REST Framework` · `Simple JWT` · `PostgreSQL` · `React + TypeScript` · `Render`

#### 📚 [図書館管理システム](https://github.com/jinw00ch01/Library)
利用者と職員がそれぞれ使う図書館管理システムです。図書の登録と検索、貸出と返却、延滞、コンテンツ、レビュー、取引先まで、多くのエンティティが絡むリレーショナルデータモデルを設計し、画面まで実装しました。

`React` · `Ant Design` · `Node.js` · `Express` · `MySQL`

**そのほか** — [Spring Boot・Spring Security・JPA によるロール別商品管理](https://github.com/jinw00ch01/WebFrameWork2_Final_Subject)

### 📓 学習記録

- [MLbasic](https://github.com/jinw00ch01/MLbasic) — 機械学習の基礎：分類評価、アンサンブル、ハイパーパラメータ調整
- [DeepL01](https://github.com/jinw00ch01/DeepL01) — 深層学習の基礎：PyTorch、CNN、LSTM、転移学習
- [DLCV](https://github.com/jinw00ch01/DLCV) — コンピュータビジョン：物体検出とインスタンスセグメンテーションのモデル群

</details>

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
- 🎬 [Wind Road demo video](https://youtu.be/RzQJm9uAX0c)
<!-- 포트폴리오 사이트, LinkedIn 링크는 준비되면 scripts/build_readme.py에서 추가 -->

---

## 📬 Contact
📧 **Email**: herofactorycjw1998@gmail.com  
I am always open to collaboration where we can learn and build together. Feel free to connect! 🙌

---

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=0:E34C26,10:DA5B0B,30:C6538C,75:3572A5,100:A371F7&height=40&section=footer&text=&fontSize=0" width="100%"/>
</p>
