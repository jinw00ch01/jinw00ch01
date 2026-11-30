<img src="https://capsule-render.vercel.app/api?type=waving&color=0:E34C26,10:DA5B0B,30:C6538C,75:3572A5,100:A371F7&height=100&section=header&text=&fontSize=0" width="100%" />

<p align="center">
  🌐 <a href="https://github.com/jinw00ch01/jinw00ch01/blob/main/README.md">한국어</a> · <a href="https://github.com/jinw00ch01/jinw00ch01/blob/main/README.en.md">English</a> · <a href="https://github.com/jinw00ch01/jinw00ch01/blob/main/README.zh.md">中文</a> · <b>日本語</b>
</p>

<p align="center">
  <img src="https://github.com/jinw00ch01.png" width="160" alt="jinw00ch01" />
</p>

<h1 align="center">🤖 jinw00ch01 | Physical AI Engineer 🦾</h1>
<h3 align="center"><i>"ロボットに知能を与える Physical AI エンジニア · Robotics × AI"</i></h3>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&size=20&pause=1000&center=true&vCenter=true&width=700&lines=Physical+AI+Engineer;Robotics+%28ROS+2%29+%C3%97+AI;Embodied+AI+%C2%B7+Cobot+Control+%C2%B7+Reinforcement+Learning;AI+Modeling+%C2%B7+LLM+Services+%C2%B7+Full-Stack+Web;Doosan+ROKEY+Bootcamp" />
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=jinw00ch01&label=Profile%20views&color=0e75b6&style=flat" />
  <img src="https://img.shields.io/github/followers/jinw00ch01?label=Followers&style=social" />
  <img src="https://img.shields.io/github/stars/jinw00ch01?label=Stars&style=social" />
</p>

---

## 💖 自己紹介

- 🤖 ロボットと AI を結びつける **Physical AI エンジニア**を目指しています。
- 🦾 関心分野：**ロボティクス（ROS 2）** · **協働ロボット制御** · **Embodied AI** · **LLM・ビジョン応用**
- 🔧 **認識（Perception）→ 判断 → 制御**とつながるロボットパイプラインと、その上で動く AI サービスを作っています。
- 🚀 **斗山ロボティクス ROKEY ブートキャンプ**で、Doosan 協働ロボット、ROS 2、AI による自動化に取り組みました。
- 🏆 動画・画像・テキスト・表形式データを扱う **AI コンペ**に継続して参加し、モデリングと実験運用を身につけました。
- 🌐 LLM サービスと Web アプリを**バックエンドからデプロイまで**一人でつないだ経験があります。
- 🎓 **Education** — 漢城大学 コンピュータ工学科

---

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

#### 🤖 [ALFRED — 地下鉄駅の自律走行エスコートロボット](https://github.com/sungyu-sung/rokey_alfred)
地下鉄駅で乗客を目的地まで案内するマルチロボットのエスコートシステムです。フロアをまたいで引き継ぐリレーエスコート、歩く速さに合わせた走行、危険を検知したときの管理者への通知に対応します。巡回とエスコートの走行、異常を検知するビジョン、ロボットの状態に応じて画面が切り替わる音声キオスク、監視サーバー、ROS と Web をつなぐブリッジで構成されています。

`ROS 2` · `Nav2 / AMCL` · `rosbridge` · `WebSocket` · `React + TypeScript` · `C++` · `Python`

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

---

## 🛠️ 技術スタック

### 🦿 ロボティクス & シミュレーション
<p align="center">
  <img src="https://img.shields.io/badge/ROS_2-22314E?style=for-the-badge&logo=ros&logoColor=white" />
  <img src="https://img.shields.io/badge/Nav2-22314E?style=for-the-badge&logo=ros&logoColor=white" />
  <img src="https://img.shields.io/badge/NVIDIA_Isaac_Sim-76B900?style=for-the-badge&logo=nvidia&logoColor=white" />
  <img src="https://img.shields.io/badge/Doosan_M0609-0067AC?style=for-the-badge&logoColor=white" />
  <img src="https://img.shields.io/badge/Intel_RealSense-0071C5?style=for-the-badge&logo=intel&logoColor=white" />
  <img src="https://img.shields.io/badge/TurtleBot4-22314E?style=for-the-badge&logo=ros&logoColor=white" />
</p>

### 🧠 AI モデル & API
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

### 💬 言語
<p align="center">
  <img src="https://skillicons.dev/icons?i=py,cpp,cs,java,js,ts" height="48" />
</p>

### 🎨 フロントエンド
<p align="center">
  <img src="https://skillicons.dev/icons?i=react,vite,tailwind,html,css" height="48" />
</p>

### ⚙️ バックエンド & API
<p align="center">
  <img src="https://skillicons.dev/icons?i=nodejs,express,fastapi,django,spring" height="48" />
</p>

### 📊 AI / ML / データ
<p align="center">
  <img src="https://skillicons.dev/icons?i=pytorch,tensorflow,opencv,sklearn" height="48" />
</p>

### 🗄 データベース
<p align="center">
  <img src="https://skillicons.dev/icons?i=mysql,postgres,sqlite,dynamodb,supabase" height="48" />
</p>

### ☁️ クラウド / DevOps / ツール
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

## 🔗 リンク
- 🐙 [GitHub](https://github.com/jinw00ch01)
- 🎬 [Wind Road デモ動画](https://youtu.be/RzQJm9uAX0c)
<!-- 포트폴리오 사이트, LinkedIn 링크는 준비되면 scripts/build_readme.py에서 추가 -->

---

## 📬 連絡先
📧 **Email**: herofactorycjw1998@gmail.com  
一緒に学び、作っていける協業はいつでも歓迎です。Feel free to connect! 🙌

---

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=0:E34C26,10:DA5B0B,30:C6538C,75:3572A5,100:A371F7&height=40&section=footer&text=&fontSize=0" width="100%"/>
</p>
