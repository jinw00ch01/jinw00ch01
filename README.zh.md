<img src="https://capsule-render.vercel.app/api?type=waving&color=0:E34C26,10:DA5B0B,30:C6538C,75:3572A5,100:A371F7&height=100&section=header&text=&fontSize=0" width="100%" />

<p align="center">
  🌐 <a href="https://github.com/jinw00ch01/jinw00ch01/blob/main/README.md">한국어</a> · <a href="https://github.com/jinw00ch01/jinw00ch01/blob/main/README.en.md">English</a> · <b>中文</b> · <a href="https://github.com/jinw00ch01/jinw00ch01/blob/main/README.ja.md">日本語</a>
</p>

<p align="center">
  <img src="https://github.com/jinw00ch01.png" width="160" alt="jinw00ch01" />
</p>

<h1 align="center">🤖 jinw00ch01 | Physical AI Engineer 🦾</h1>
<h3 align="center"><i>"为机器人赋予智能的 Physical AI 工程师 · Robotics × AI"</i></h3>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&size=20&pause=1000&center=true&vCenter=true&width=700&lines=Physical+AI+Engineer;Robotics+%28ROS+2%29+%C3%97+AI;Embodied+AI+%C2%B7+Cobot+Control+%C2%B7+Reinforcement+Learning;AI+Modeling+%C2%B7+LLM+Services+%C2%B7+Full-Stack+Web;Doosan+ROKEY+Bootcamp" />
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=jinw00ch01&label=Profile%20views&color=0e75b6&style=flat" />
  <img src="https://img.shields.io/github/followers/jinw00ch01?label=Followers&style=social" />
  <img src="https://img.shields.io/github/stars/jinw00ch01?label=Stars&style=social" />
</p>

---

## 💖 关于我

- 🤖 目标是成为融合机器人与 AI 的 **Physical AI 工程师**。
- 🦾 关注领域：**机器人学（ROS 2）** · **协作机器人控制** · **Embodied AI** · **LLM 与视觉应用**
- 🔧 搭建从**感知（Perception）→ 决策 → 控制**的机器人流水线，以及运行在其之上的 AI 服务。
- 🚀 在**斗山机器人 ROKEY 训练营**中实践了 Doosan 协作机器人、ROS 2 和基于 AI 的自动化。
- 🏆 持续参加涉及视频、图像、文本和表格数据的 **AI 竞赛**，积累建模与实验管理经验。
- 🌐 有独立完成 LLM 服务和 Web 应用**从后端到部署**全流程的经验。
- 🎓 **Education** — 汉城大学 计算机工程系

---

## 📌 主要项目

### 🦾 Physical AI · 机器人

> 在真实协作机器人和仿真环境中，将感知、决策与控制串成一条完整流程的项目。

#### 🥞 [精灵松饼工坊 — 协作机器人松饼工序自动化](https://github.com/jinw00ch01/ROKEY7_FIRST_PROJECT)
一台协作机器人自行更换多种工具，完成从放置面团到撒配料的烹饪工序。通过力控制和柔顺控制处理柔软的面团，并在网页自助终端和管理后台完成下单、暂停以及保护性停止后的恢复。我负责工序整合、Firebase 后端和停止后的恢复流程。

`ROS 2 Humble` · `Python` · `Doosan M0609` · `Firebase` · `Force / Compliance Control`

#### 🥜 [语音下单的坚果 Pick & Place 协作机器人系统](https://github.com/jinw00ch01/ROKEY7_SECOND_PROJECT)
用语音下单后，协作机器人按种类抓取坚果并送上传送带。通过旋转框（OBB）检测计算抓取方向，对粘在一起的坚果先推开再抓取，并重新计数补足掉落的数量。我负责检测模型训练，以及感知、任务管理和机器人控制流水线的整合。

`ROS 2` · `YOLOv8-OBB` · `RealSense` · `Whisper` · `Supabase` · `React + Three.js`

#### 🪐 [SuperDOGE — 火星资源采集探测车自主任务栈](https://github.com/jinw00ch01/SuperDOGE)
在程序化生成的火星地形上，多台探测车在没有地图的情况下出发，寻找矿物，用机械臂抓取装载并返回基地。我接手团队项目后独立改进，把演示用的临时方案替换为基于传感器的建图、仅靠摩擦力的抓取以及自己实现的 PPO 强化学习策略，并在与原版相同的条件下重新测量以确认改进效果。

↳ [原团队项目（负责感知与机械臂操作部分）](https://github.com/sungyu-sung/a-2_isaac)

`ROS 2 Jazzy` · `NVIDIA Isaac Sim` · `PhysX` · `PyTorch (PPO)` · `YOLO`

#### 🤖 [ALFRED — 地铁站自主引导护送机器人](https://github.com/sungyu-sung/rokey_alfred)
在地铁站内把乘客引导到目的地的多机器人护送系统。支持跨楼层交接的接力护送、配合步行速度的行驶，以及在检测到危险情况时通知管理员。我负责随机器人状态切换画面的自助终端、语音输入、监控服务器，以及连接 ROS 与 Web 的桥接模块。

`ROS 2` · `Nav2 / AMCL` · `rosbridge` · `WebSocket` · `React + TypeScript` · `C++` · `Python`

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
解读新闻和有影响力人物的言论对股价影响的团队项目。采集新闻和推文并进行情感分析，将其与发布之后的股价变动关联起来构建训练数据，再训练时间序列模型。我负责数据采集、情感分析和建模。

`FinBERT` · `VADER` · `LSTM` · `yfinance` · `Finnhub API` · `Pandas`

#### 🕵️ [生成式 AI 文本判别挑战赛](https://github.com/jinw00ch01/2025_SW_Centered_AI_Division)
判别一段文字出自人类还是生成式 AI 的韩语任务。训练标签只标在整篇文章上，而评测以段落为单位，我用文档与段落的层次建模来解决这一差异，并构建了韩语特有特征以及 Transformer 与提升树的集成。

`Transformers` · `RoBERTa` · `XGBoost` · `LightGBM` · `Korean NLP`

**其他** — [隐藏字母图像分类与 GPU 训练流水线优化](https://github.com/jinw00ch01/hidden_letters_prediction)

### 🧠 AI 服务 · 全栈 Web

> 把 LLM 接入真实的服务流程，并亲手打通后端、前端、数据库直至部署的项目。

#### 🌏 [Wind Road — AI 定制旅行行程生成平台](https://github.com/jinw00ch01/TravelAIPlatform)
输入旅行风格、时间、人数、航班和住宿后，由 AI 生成考虑真实地点与移动时间的行程的无服务器平台。通过外部 API 对接航班和酒店搜索，在地图上可视化行程，并按账号保存。我负责首页、旅行规划器以及航班和住宿对接函数。

[🎬 演示视频](https://youtu.be/RzQJm9uAX0c)

`React` · `Tailwind CSS` · `AWS Lambda` · `API Gateway` · `DynamoDB` · `Cognito` · `Gemini API` · `Amadeus` · `Mapbox`

#### 🚗 [BlackBox — 道路交通法规 RAG 聊天机器人](https://github.com/jinw00ch01/BlackBox)
询问道路交通法规时，会连同检索到的依据一起作答的 RAG 聊天机器人。我实现了同时返回 Knowledge Base 检索结果和 LLM 回答的 API，并把 API 服务器迁移为无服务器函数。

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

---

## 🛠️ 技术栈

### 🦿 机器人与仿真
<p align="center">
  <img src="https://img.shields.io/badge/ROS_2-22314E?style=for-the-badge&logo=ros&logoColor=white" />
  <img src="https://img.shields.io/badge/Nav2-22314E?style=for-the-badge&logo=ros&logoColor=white" />
  <img src="https://img.shields.io/badge/NVIDIA_Isaac_Sim-76B900?style=for-the-badge&logo=nvidia&logoColor=white" />
  <img src="https://img.shields.io/badge/Doosan_M0609-0067AC?style=for-the-badge&logoColor=white" />
  <img src="https://img.shields.io/badge/Intel_RealSense-0071C5?style=for-the-badge&logo=intel&logoColor=white" />
  <img src="https://img.shields.io/badge/TurtleBot4-22314E?style=for-the-badge&logo=ros&logoColor=white" />
</p>

### 🧠 AI 模型与 API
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

### 💬 编程语言
<p align="center">
  <img src="https://skillicons.dev/icons?i=py,cpp,cs,java,js,ts" height="48" />
</p>

### 🎨 前端
<p align="center">
  <img src="https://skillicons.dev/icons?i=react,vite,tailwind,html,css" height="48" />
</p>

### ⚙️ 后端与 API
<p align="center">
  <img src="https://skillicons.dev/icons?i=nodejs,express,fastapi,django,spring" height="48" />
</p>

### 📊 AI / ML / 数据
<p align="center">
  <img src="https://skillicons.dev/icons?i=pytorch,tensorflow,opencv,sklearn" height="48" />
</p>

### 🗄 数据库
<p align="center">
  <img src="https://skillicons.dev/icons?i=mysql,postgres,sqlite,dynamodb,supabase" height="48" />
</p>

### ☁️ 云 / DevOps / 工具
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

## 🔗 链接
- 🐙 [GitHub](https://github.com/jinw00ch01)
- 🎬 [Wind Road 演示视频](https://youtu.be/RzQJm9uAX0c)
<!-- 포트폴리오 사이트, LinkedIn 링크는 준비되면 scripts/build_readme.py에서 추가 -->

---

## 📬 联系方式
📧 **Email**: herofactorycjw1998@gmail.com  
欢迎任何可以一起学习、一起创造的合作。Feel free to connect! 🙌

---

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=0:E34C26,10:DA5B0B,30:C6538C,75:3572A5,100:A371F7&height=40&section=footer&text=&fontSize=0" width="100%"/>
</p>
