<img src="https://capsule-render.vercel.app/api?type=waving&color=0:E34C26,10:DA5B0B,30:C6538C,75:3572A5,100:A371F7&height=100&section=header&text=&fontSize=0" width="100%" />

<p align="center">
  🌐 <a href="https://github.com/jinw00ch01/jinw00ch01/blob/main/README.md">한국어</a> · <b>English</b> · <a href="https://github.com/jinw00ch01/jinw00ch01/blob/main/README.zh.md">中文</a> · <a href="https://github.com/jinw00ch01/jinw00ch01/blob/main/README.ja.md">日本語</a>
</p>

<p align="center">
  <img src="https://github.com/jinw00ch01.png" width="160" alt="jinw00ch01" />
</p>

<h1 align="center">🤖 jinw00ch01 | Physical AI Engineer 🦾</h1>
<h3 align="center"><i>"A Physical AI engineer who gives robots intelligence · Robotics × AI"</i></h3>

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

- 🤖 I aim to be a **Physical AI engineer** who brings robotics and AI together.
- 🦾 Interests: **Robotics (ROS 2)** · **Collaborative robot control** · **Embodied AI** · **LLM and vision applications**
- 🔧 I build robot pipelines that run from **perception to decision to control**, along with the AI services that sit on top of them.
- 🚀 At the **Doosan Robotics ROKEY Bootcamp** I worked with Doosan collaborative robots, ROS 2, and AI-driven automation.
- 🏆 I regularly join **AI competitions** on video, image, text, and tabular data, where I practice modeling and running experiments.
- 🌐 I have built LLM services and web apps end to end, **from backend to deployment**.
- 🎓 **Education** — Computer Engineering, Hansung University

---

## 📌 Featured Projects

### 🦾 Physical AI · Robotics

> Projects that tie perception, decision, and control into one flow, on real collaborative robots and in simulation.

#### 🥞 [Fairy Pancake Workshop — pancake process automation with a collaborative robot](https://github.com/jinw00ch01/ROKEY7_FIRST_PROJECT)
A single collaborative robot swaps tools on its own and runs the cooking process from placing the dough to adding toppings. Force and compliance control handle the soft dough, and a web kiosk and admin dashboard cover ordering, pausing, and recovery from protective stops. I worked on process integration, the Firebase backend, and the stop-and-recover flow.

`ROS 2 Humble` · `Python` · `Doosan M0609` · `Firebase` · `Force / Compliance Control`

#### 🥜 [Voice-ordered nut pick and place with a collaborative robot](https://github.com/jinw00ch01/ROKEY7_SECOND_PROJECT)
You order by voice and the robot picks nuts by type and sends them out on a conveyor. Oriented bounding box detection gives the grasp direction, clustered nuts are pushed apart before picking, and dropped items are recounted and refilled. I trained the detection model and integrated the perception, task management, and robot control pipeline.

`ROS 2` · `YOLOv8-OBB` · `RealSense` · `Whisper` · `Supabase` · `React + Three.js`

#### 🪐 [SuperDOGE — autonomous mission stack for Mars resource-collecting rovers](https://github.com/jinw00ch01/SuperDOGE)
On procedurally generated Mars terrain, several rovers start without a map, find minerals, pick them up with a robot arm, and return to base. I took over a team project and improved it on my own, replacing demo shortcuts with sensor-based mapping, friction-only grasping, and a PPO policy I implemented myself, then re-measured against the original under the same conditions.

↳ [Original team project (I owned the perception and manipulation track)](https://github.com/sungyu-sung/a-2_isaac)

`ROS 2 Jazzy` · `NVIDIA Isaac Sim` · `PhysX` · `PyTorch (PPO)` · `YOLO`

#### 🤖 [ALFRED — autonomous escort robot for subway stations](https://github.com/sungyu-sung/rokey_alfred)
A multi-robot escort system that guides passengers to their destination inside a subway station. It supports relay escorts handed over between floors, driving matched to walking pace, and alerts to staff when a hazard is detected. I built the kiosk whose screens follow the robot state, the voice input, the monitoring server, and the bridge between ROS and the web.

`ROS 2` · `Nav2 / AMCL` · `rosbridge` · `WebSocket` · `React + TypeScript` · `C++` · `Python`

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
A team project that reads how news and statements by influential figures move stock prices. We collected news and tweets, applied sentiment analysis, linked each item to the price movement that followed to build training data, and trained a time-series model. I handled data collection, sentiment analysis, and modeling.

`FinBERT` · `VADER` · `LSTM` · `yfinance` · `Finnhub API` · `Pandas`

#### 🕵️ [Generative AI text detection challenge](https://github.com/jinw00ch01/2025_SW_Centered_AI_Division)
A Korean-language task that decides whether a paragraph was written by a person or by generative AI. Training labels exist only for whole documents while evaluation is per paragraph, so I addressed the gap with hierarchical document and paragraph modeling, plus Korean-specific features and an ensemble of transformers and boosting models.

`Transformers` · `RoBERTa` · `XGBoost` · `LightGBM` · `Korean NLP`

**Also** — [Hidden letter image classification and GPU training pipeline tuning](https://github.com/jinw00ch01/hidden_letters_prediction)

### 🧠 AI Services · Full-Stack Web

> Projects that put LLMs into a real service flow and connect backend, frontend, database, and deployment end to end.

#### 🌏 [Wind Road — AI-powered personalized travel itinerary platform](https://github.com/jinw00ch01/TravelAIPlatform)
A serverless platform where you enter your travel style, dates, party size, flights, and lodging, and AI builds an itinerary that accounts for real places and travel time. Flight and hotel search are integrated through external APIs, itineraries are drawn on a map, and plans are saved per account. I built the home screen, the travel planner, and the flight and lodging functions.

[🎬 Demo video](https://youtu.be/RzQJm9uAX0c)

`React` · `Tailwind CSS` · `AWS Lambda` · `API Gateway` · `DynamoDB` · `Cognito` · `Gemini API` · `Amadeus` · `Mapbox`

#### 🚗 [BlackBox — RAG chatbot for road traffic regulations](https://github.com/jinw00ch01/BlackBox)
A RAG chatbot that answers questions about road traffic regulations together with the retrieved sources. I built the API that returns Knowledge Base search results alongside the LLM answer, and moved the API server to a serverless function.

`FastAPI` · `AWS Bedrock Knowledge Base` · `AWS Lambda` · `React` · `Tailwind CSS`

#### 📰 [Rokey News — news summary and sentiment analysis web service](https://github.com/jinw00ch01/ROKEY_news)
A service that collects news, adds LLM summaries and positive or negative sentiment, and lets you search and filter on the web. I connected the backend, frontend, database migrations, CI/CD, and cloud deployment on my own.

`FastAPI` · `SQLAlchemy` · `PostgreSQL` · `React + TypeScript` · `Gemini API` · `GitHub Actions` · `Render`

#### 🧸 [ReactionAI — AI that analyzes an emotion diary](https://github.com/jinw00ch01/Reaction)
A web service where you write about the day's feelings and AI returns an analysis. I implemented sign-up and token-based authentication, diary writing and history, and LLM response generation.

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
