#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""프로필 README를 4개 언어(ko, en, zh, ja)로 생성한다.

내용을 고칠 때는 이 파일의 문구를 고친 뒤 `python3 scripts/build_readme.py`를 실행한다.
README.md 한 파일 안에 언어별 접이식 블록(<details>)이 만들어진다. 순서는 English, 한국어, 中文, 日本語이고 English만 펼쳐진 상태로 시작한다.
소개와 프로젝트 설명은 언어별 블록에, Tech Stack 등 언어와 무관한 부분은 아래에 한 번만 둔다.
포트폴리오 사이트 배너 assets/portfolio-{en,ko,zh,ja}.svg 도 이 스크립트가 함께 만든다. 영어 배너는 맨 위 공통 영역에, 나머지는 각 언어 블록 첫머리에 들어간다.
규칙: 프로젝트 설명에는 구체적인 수치를 넣지 않는다.
문체: 문장마다 새 사실을 담고, 굵은 글씨로 꾸미거나 줄표(—)로 이어 붙이지 않는다. 제목의 구분은 콜론으로 한다.
한국어 문장은 humanizer-ko(https://github.com/rkttu/humanizer-ko)의 패턴을 기준으로 다듬었다. 번역투 수식어("~ 기반", "~된")와 "진행하다·이뤄지다" 같은 늘어진 서술어를 피하고, 명사 앞에 꾸밈말이 길게 쌓이면 문장을 나눈다.
"""
import os
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
USER = "jinw00ch01"
LANGS = ["en", "ko", "zh", "ja"]  # 블록 순서
DEFAULT_LANG = "en"  # 처음부터 펼쳐 둘 언어
SHARED = "en"  # 언어 블록 밖 공통 영역에 쓰는 언어
LANG_NAMES = {"ko": "한국어", "en": "English", "zh": "中文", "ja": "日本語"}
GRADIENT = "0:E34C26,10:DA5B0B,30:C6538C,75:3572A5,100:A371F7"
# 포트폴리오 사이트 주소. 커스텀 도메인을 붙이면 이 값만 바꾸고 다시 생성한다.
PORTFOLIO_URL = "https://jinw00ch01.com"

T = {
    "tagline": {
        "ko": "로봇에 지능을 입히는 Physical AI 공학자 · Robotics × AI",
        "en": "A Physical AI engineer who builds intelligence into robots · Robotics × AI",
        "zh": "为机器人赋予智能的 Physical AI 工程师 · Robotics × AI",
        "ja": "ロボットに知能を与える Physical AI エンジニア · Robotics × AI",
    },
    "about_h": {"ko": "💖 About Me", "en": "💖 About Me", "zh": "💖 关于我", "ja": "💖 自己紹介"},
    "about": {
        "ko": [
            "🤖 로봇과 AI를 결합하는 Physical AI 공학자가 목표입니다.",
            "🦾 관심 분야는 로보틱스(ROS 2), 협동로봇 제어, Embodied AI, LLM·비전 응용입니다.",
            "🔧 인식에서 판단, 제어로 이어지는 로봇 파이프라인과 그 위에서 돌아가는 AI 서비스를 만듭니다.",
            "🚀 두산로보틱스 ROKEY 부트캠프에서 Doosan 협동로봇, ROS 2, AI를 활용한 자동화를 다뤘습니다.",
            "🏆 영상, 이미지, 텍스트, 정형 데이터를 다루는 AI 경진대회에 꾸준히 나가면서 모델링과 실험 운영을 익혔습니다.",
            "🌐 LLM 서비스와 웹 앱을 백엔드부터 배포까지 직접 만들어 봤습니다.",
            "🎓 학력: 한성대학교 컴퓨터공학과",
        ],
        "en": [
            "🤖 I want to become a Physical AI engineer who brings robotics and AI together.",
            "🦾 My interests are robotics with ROS 2, collaborative robot control, embodied AI, and LLM and vision applications.",
            "🔧 I build robot pipelines that go from perception through decision to control, along with the AI services on top of them.",
            "🚀 At the Doosan Robotics ROKEY Bootcamp I worked with Doosan collaborative robots, ROS 2, and AI-based automation.",
            "🏆 I regularly enter AI competitions on video, image, text, and tabular data, which is how I've practiced modeling and running experiments.",
            "🌐 I've built LLM services and web apps end to end, from the backend through deployment.",
            "🎓 Education: Computer Engineering, Hansung University",
        ],
        "zh": [
            "🤖 我的目标是成为把机器人和 AI 结合起来的 Physical AI 工程师。",
            "🦾 关注领域：机器人学（ROS 2）、协作机器人控制、Embodied AI、LLM 与视觉应用。",
            "🔧 我搭建从感知、决策到控制的机器人流水线，也做运行在它上面的 AI 服务。",
            "🚀 在斗山机器人 ROKEY 训练营里，我用 Doosan 协作机器人和 ROS 2 做过基于 AI 的自动化。",
            "🏆 我一直在参加视频、图像、文本和表格数据方向的 AI 竞赛，在比赛中练习建模和实验管理。",
            "🌐 我做过 LLM 服务和 Web 应用，从后端到部署都是自己完成的。",
            "🎓 学历：汉城大学 计算机工程系",
        ],
        "ja": [
            "🤖 ロボットと AI を結びつける Physical AI エンジニアを目指しています。",
            "🦾 関心分野は、ロボティクス（ROS 2）、協働ロボット制御、Embodied AI、LLM・ビジョン応用です。",
            "🔧 認識から判断、制御までつながるロボットのパイプラインと、その上で動く AI サービスを作っています。",
            "🚀 斗山ロボティクスの ROKEY ブートキャンプで、Doosan 協働ロボット、ROS 2、AI を使った自動化に取り組みました。",
            "🏆 動画・画像・テキスト・表形式データの AI コンペに継続して参加し、モデリングと実験の回し方を身につけてきました。",
            "🌐 LLM サービスや Web アプリを、バックエンドからデプロイまで自分で手がけた経験があります。",
            "🎓 学歴：漢城大学 コンピュータ工学科",
        ],
    },
    "certs_h": {"ko": "📜 자격증 · 어학", "en": "📜 Certifications", "zh": "📜 证书 · 语言", "ja": "📜 資格 · 語学"},
    "certs_cols": {
        "ko": ["이름", "시행처", "취득일"],
        "en": ["Name", "Issued by", "Date"],
        "zh": ["名称", "颁发机构", "取得日期"],
        "ja": ["名称", "実施機関", "取得日"],
    },
    # {url} 에는 포트폴리오 홈의 자격증 코너 주소가 들어간다.
    "certs_note": {
        "ko": "개인정보를 가린 증명서는 [포트폴리오 사이트]({url})에서 볼 수 있습니다.",
        "en": "You can view the certificates, with personal details hidden, on my [portfolio website]({url}).",
        "zh": "遮盖个人信息后的证书可以在[作品集网站]({url})查看。",
        "ja": "個人情報を隠した証明書は[ポートフォリオサイト]({url})で確認できます。",
    },
    "projects_h": {"ko": "📌 주요 프로젝트", "en": "📌 Featured Projects", "zh": "📌 主要项目", "ja": "📌 主なプロジェクト"},
    "more": {"ko": "그 외", "en": "Also", "zh": "其他", "ja": "そのほか"},
    "colon": {"ko": ": ", "en": ": ", "zh": "：", "ja": "："},
    "demo": {"ko": "🎬 시연영상", "en": "🎬 Demo video", "zh": "🎬 演示视频", "ja": "🎬 デモ動画"},
    "stack_h": {"ko": "🛠️ Tech Stack", "en": "🛠️ Tech Stack", "zh": "🛠️ 技术栈", "ja": "🛠️ 技術スタック"},
    "links_h": {"ko": "🔗 Links", "en": "🔗 Links", "zh": "🔗 链接", "ja": "🔗 リンク"},
    "portfolio_link": {"ko": "포트폴리오 사이트", "en": "Portfolio website", "zh": "作品集网站", "ja": "ポートフォリオサイト"},
    # 포트폴리오 배너(assets/portfolio-*.svg) 문구
    "banner_label": {"ko": "포트폴리오 사이트", "en": "PORTFOLIO WEBSITE", "zh": "作品集网站", "ja": "ポートフォリオサイト"},
    "banner_sub": {"ko": "프로젝트 · 기술 스택 · 연락처", "en": "Projects · Skills · Contact", "zh": "项目 · 技术栈 · 联系方式", "ja": "プロジェクト · 技術スタック · 連絡先"},
    "banner_cta": {"ko": "사이트 바로가기", "en": "Visit website", "zh": "访问网站", "ja": "サイトを見る"},
    "demo_link": {"ko": "Wind Road 시연영상", "en": "Wind Road demo video", "zh": "Wind Road 演示视频", "ja": "Wind Road デモ動画"},
    "contact_h": {"ko": "📬 Contact", "en": "📬 Contact", "zh": "📬 联系方式", "ja": "📬 連絡先"},
    "contact": {
        "ko": "함께 배우고 만들어 갈 분이라면 언제든 연락 주세요. Feel free to connect! 🙌",
        "en": "If you'd like to learn or build something together, I'd be glad to hear from you. Feel free to connect! 🙌",
        "zh": "如果想一起学习、一起做点东西，随时欢迎联系我。Feel free to connect! 🙌",
        "ja": "一緒に学んだり何かを作ったりしたい方は、いつでもご連絡ください。Feel free to connect! 🙌",
    },
}

# 자격증과 어학 성적. 최근에 받은 것부터 적는다.
# 이름과 기관은 포트폴리오의 content/profile.json, content/translations/*/profile.json 의 certifications 와 같게 둔다.
CERTS = [
    {
        "date": "2026.12.18",
        "name": {
            "ko": "정보처리기사",
            "en": "Engineer Information Processing",
            "zh": "信息处理技师（韩国国家技术资格）",
            "ja": "情報処理技師（韓国国家技術資格）",
        },
        "issuer": {
            "ko": "한국산업인력공단",
            "en": "Human Resources Development Service of Korea",
            "zh": "韩国产业人力公团",
            "ja": "韓国産業人力公団",
        },
    },
    {
        "date": "2026.10.04",
        "name": {
            "ko": "TOEIC Speaking IM2",
            "en": "TOEIC Speaking, Intermediate Mid 2",
            "zh": "TOEIC Speaking IM2",
            "ja": "TOEIC Speaking IM2",
        },
        "issuer": {
            "ko": "YBM 한국TOEIC위원회",
            "en": "YBM Korea TOEIC Committee",
            "zh": "YBM 韩国 TOEIC 委员会",
            "ja": "YBM 韓国 TOEIC 委員会",
        },
    },
    {
        "date": "2024.09.06",
        "name": {
            "ko": "데이터분석준전문가(ADsP)",
            "en": "ADsP (Advanced Data Analytics Semi-Professional)",
            "zh": "数据分析准专家（ADsP）",
            "ja": "データ分析準専門家（ADsP）",
        },
        "issuer": {
            "ko": "한국데이터산업진흥원",
            "en": "Korea Data Agency (K-DATA)",
            "zh": "韩国数据产业振兴院",
            "ja": "韓国データ産業振興院",
        },
    },
]

# 섹터: (제목, 한 줄 소개, 프로젝트 카드 목록, 짧은 목록)
# 카드: emoji, repo(owner/name), tags, 언어별 (제목, 설명), extra(선택)
SECTORS = [
    {
        "title": {"ko": "🦾 Physical AI · Robotics", "en": "🦾 Physical AI · Robotics", "zh": "🦾 Physical AI · 机器人", "ja": "🦾 Physical AI · ロボティクス"},
        "lead": {
            "ko": "실제 협동로봇과 시뮬레이션에서 인식부터 판단, 제어까지 이어지도록 만든 프로젝트입니다.",
            "en": "These projects connect perception, decision-making, and control on real collaborative robots and in simulation.",
            "zh": "在真实的协作机器人和仿真环境里，把感知、决策和控制连起来的项目。",
            "ja": "実機の協働ロボットとシミュレーションで、認識・判断・制御をつなげたプロジェクトです。",
        },
        "cards": [
            dict(emoji="🥞", repo=f"{USER}/ROKEY7_FIRST_PROJECT", tags="ROS 2 Humble · Python · Doosan M0609 · Firebase · Force / Compliance Control",
                 ko=("요정의 팬케이크 공방: 협동로봇 팬케이크 공정 자동화",
                     "협동로봇 한 대가 도구를 스스로 바꿔 끼우며 반죽을 올리는 단계부터 토핑까지 조리합니다. 무른 반죽은 힘 제어와 컴플라이언스 제어로 다룹니다. 주문, 일시정지, 보호정지 후 복구는 웹 키오스크와 관리자 대시보드에서 처리합니다."),
                 en=("Fairy Pancake Workshop: pancake process automation with a collaborative robot",
                     "One collaborative robot changes its own tools and runs the cooking process, from placing the dough to adding the toppings. Force and compliance control let it handle soft dough. Ordering, pausing, and recovery from protective stops go through a web kiosk and an admin dashboard."),
                 zh=("精灵松饼工坊：协作机器人松饼工序自动化",
                     "一台协作机器人自己更换工具，完成从放面团到撒配料的整个烹饪工序。柔软的面团靠力控制和柔顺控制来处理。下单、暂停以及保护性停止后的恢复，都可以在网页自助终端和管理后台操作。"),
                 ja=("妖精のパンケーキ工房：協働ロボットによるパンケーキ工程の自動化",
                     "一台の協働ロボットがツールを自分で持ち替えながら、生地を置くところからトッピングまでの調理工程をこなします。柔らかい生地は力制御とコンプライアンス制御で扱います。注文、一時停止、保護停止からの復帰は、Web キオスクと管理者ダッシュボードから操作できます。")),
            dict(emoji="🥜", repo=f"{USER}/ROKEY7_SECOND_PROJECT", tags="ROS 2 · YOLOv8-OBB · RealSense · Whisper · Supabase · React + Three.js",
                 ko=("음성 주문 견과류 Pick & Place 협동로봇 시스템",
                     "말로 주문하면 협동로봇이 견과류를 종류별로 집어 컨베이어로 내보냅니다. 파지 방향은 회전 박스(OBB) 검출 결과로 정하고, 서로 붙은 알은 밀어서 떼어 낸 뒤 집으며, 떨어뜨린 만큼은 다시 세어 채워 넣습니다. 음성 대화 웹, 실시간 데이터베이스, 인식, 작업 관리, 로봇 제어, 컨베이어가 하나의 ROS 2 시스템으로 함께 돌아갑니다."),
                 en=("Voice-ordered nut pick and place with a collaborative robot",
                     "Customers order by voice, and the robot picks nuts by type and sends them out on a conveyor. Oriented bounding box detection gives the grasp direction. Nuts stuck together are pushed apart before picking, and any that drop are recounted and refilled. The voice web app, real-time database, perception, task management, robot control, and conveyor all run as one ROS 2 system."),
                 zh=("语音下单的坚果 Pick & Place 协作机器人系统",
                     "用户用语音下单，协作机器人按种类抓取坚果，再送上传送带。抓取方向由旋转框（OBB）检测算出；粘在一起的坚果先推开再抓，掉落的数量会重新清点并补齐。语音对话网页、实时数据库、感知、任务管理、机器人控制和传送带在同一个 ROS 2 系统里协同运行。"),
                 ja=("音声注文によるナッツ Pick & Place 協働ロボットシステム",
                     "声で注文すると、協働ロボットがナッツを種類ごとにつまんでコンベヤへ送り出します。把持方向は回転ボックス（OBB）検出から求め、くっついた粒は押して離してからつかみ、落とした分は数え直して補充します。音声対話の Web、リアルタイムデータベース、認識、タスク管理、ロボット制御、コンベヤが、一つの ROS 2 システムのなかで連動しています。")),
            dict(emoji="🪐", repo=f"{USER}/SuperDOGE", tags="ROS 2 Jazzy · NVIDIA Isaac Sim · PhysX · PyTorch (PPO) · YOLO",
                 extra=("sungyu-sung/a-2_isaac", {
                     "ko": "원본 팀 프로젝트",
                     "en": "Original team project",
                     "zh": "原团队项目",
                     "ja": "元のチームプロジェクト"}),
                 ko=("SuperDOGE: 화성 자원 채취 로버 자율 임무 스택",
                     "절차적으로 생성한 화성 지형에서 로버 여러 대가 지도 없이 출발해 광물을 찾고, 로봇 팔로 집어 실은 뒤 기지로 돌아옵니다. 팀 프로젝트를 이어받아 혼자 개선했습니다. 시연용 임시방편은 센서로 만드는 지도, 마찰만으로 들어 올리는 파지, 직접 구현한 PPO 강화학습 정책으로 바꿨습니다. 원본과 같은 조건에서 다시 측정해 나아진 것도 확인했습니다."),
                 en=("SuperDOGE: autonomous mission stack for Mars resource-collecting rovers",
                     "Several rovers start on procedurally generated Mars terrain with no map. They find minerals, pick them up with a robot arm, and bring them back to base. I took over this team project and kept improving it on my own. I replaced the demo shortcuts with sensor-based mapping, friction-only grasping, and a PPO policy I implemented myself, then measured again under the original conditions to confirm the improvement."),
                 zh=("SuperDOGE：火星资源采集探测车自主任务栈",
                     "在程序化生成的火星地形上，多台探测车不带地图出发，寻找矿物，用机械臂抓起装车，然后返回基地。我接手了这个团队项目并独自继续改进：把演示用的临时方案换成基于传感器的建图、只靠摩擦力的抓取，以及自己实现的 PPO 强化学习策略，再在与原版相同的条件下重新测量，确认了改进。"),
                 ja=("SuperDOGE：火星資源採取ローバーの自律ミッションスタック",
                     "手続き生成された火星の地形で、複数のローバーが地図なしで出発し、鉱物を探してロボットアームで積み込み、基地へ戻ります。チームプロジェクトを引き継いで、一人で改良を続けました。デモ用の間に合わせを、センサーによる地図作成、摩擦だけで持ち上げる把持、自分で実装した PPO 強化学習ポリシーに置き換え、元と同じ条件で測り直して改善を確かめています。")),
            dict(emoji="🚒", repo=f"{USER}/Hotdog_Mujoco", tags="MuJoCo · MuJoCo Warp · rsl_rl (PPO) · ROS 2 Jazzy · C++17 · Python",
                 ko=("Hotdog_Mujoco: 드론과 사족보행 로봇 두 대의 화재 수색 · 진압 시뮬레이션",
                     "PinkLAB 로보월드 2026 세미나에서 배운 MuJoCo와 ROS 2로 만든 소방 사족보행 로봇 시뮬레이션입니다. 서울 도심의 고층 건물에서 정찰 드론이 유리 외벽을 훑어 불이 난 층을 찾고, 물대포를 단 Unitree Go2 두 대가 그 층을 나눠 맡아 비상계단으로 올라가 불을 끄고 사람의 위치를 알립니다. 걷기와 계단 오르기는 MuJoCo Warp와 PPO로 학습한 정책 하나가 맡고, 불과 연기, 사람은 학습한 모델 없이 세그멘테이션 렌더와 광선 투사로 찾아 거리를 잽니다. 로봇은 걸어 다니거나 대피하는 사람을 피해 움직이고, Web HUD에서 드론과 로봇을 골라 보며 하나씩 수동으로 개시할 수 있습니다."),
                 en=("Hotdog_Mujoco: fire search and suppression simulation with a drone and two quadruped robots",
                     "A firefighting quadruped robot simulation built with MuJoCo and ROS 2, which I learned at the PinkLAB ROBOTWORLD 2026 seminar. In a high-rise building in downtown Seoul, a scout drone scans the glass facade to find the floors on fire. Two Unitree Go2 robots with water cannons split those floors, climb the emergency stairs, put out the fires, and report where people are. One policy trained with MuJoCo Warp and PPO handles walking and stair climbing. Fire, smoke, and people are found and ranged without a trained detector, using a segmentation render and ray casting. The robots avoid people who walk around or evacuate, and a Web HUD lets you pick the drone or either robot and start each one by hand."),
                 zh=("Hotdog_Mujoco：无人机与两台四足机器人的火灾搜索与灭火仿真",
                     "用在 PinkLAB ROBOTWORLD 2026 研讨会上学到的 MuJoCo 和 ROS 2 制作的消防四足机器人仿真。在首尔市中心的一栋高层建筑中，侦察无人机扫描玻璃幕墙找出着火楼层，两台装有水炮的 Unitree Go2 分担这些楼层，沿疏散楼梯上楼灭火并报告人员位置。行走和爬楼梯由一个用 MuJoCo Warp 和 PPO 训练的策略完成；火、烟和人的发现与测距不依赖训练出来的模型，只用分割渲染和光线投射。机器人会避让走动和疏散的人，在 Web HUD 中可以分别选中无人机和机器人查看，并逐个手动启动。"),
                 ja=("Hotdog_Mujoco：ドローンと四足歩行ロボット二台による火災捜索・消火シミュレーション",
                     "PinkLAB ROBOTWORLD 2026 セミナーで学んだ MuJoCo と ROS 2 で作った、消防四足歩行ロボットのシミュレーションです。ソウル都心の高層ビルで偵察ドローンがガラス外壁をスキャンして火災階を見つけ、放水砲を載せた Unitree Go2 二台がその階を分担し、非常階段を上って火を消し、人の位置を知らせます。歩行と階段の上り下りは MuJoCo Warp と PPO で学習した一つのポリシーが担い、火、煙、人は学習モデルを使わず、セグメンテーションレンダーとレイキャストで見つけて距離を測ります。ロボットは歩き回る人や避難する人を避けて進み、Web HUD ではドローンとロボットを選んで表示し、一つずつ手動で開始できます。")),
            dict(emoji="🤖", repo=f"{USER}/Rokey_4th_Alfred", tags="ROS 2 · Nav2 / AMCL · YOLO · ArUco · rosbridge · WebSocket · WebRTC · React + TypeScript · Flask · Supabase",
                 extra=("sungyu-sung/rokey_alfred", {
                     "ko": "원본 팀 저장소",
                     "en": "Original team repository",
                     "zh": "原团队仓库",
                     "ja": "元のチームリポジトリ"}),
                 ko=("ALFRED: 지하철 자율주행 에스코트 로봇",
                     "지하철역에서 로봇 여러 대가 승객을 목적지까지 데려다주는 에스코트 시스템입니다. 층을 옮겨야 하면 도착하는 층의 로봇이 엘리베이터에서 승객을 이어받는 릴레이 방식으로 안내합니다. 로봇은 마커로 승객을 따라가며 걸음 속도에 맞춰 움직이고, 순찰 중 화재나 부상자, 위험물을 발견하면 비상 대응에 들어가 관리자에게 알립니다. 구성은 순찰·에스코트 주행, 깊이 카메라로 이상 상황을 찾는 비전, 다국어 음성 키오스크, 관제 대시보드와 3D 관제 화면, ROS와 웹을 잇는 브릿지입니다. 키오스크에는 시각장애인 모드가 있고 로봇 상태에 따라 화면이 바뀌며, 관제 대시보드와 3D 관제 화면은 현장 밖에서도 볼 수 있습니다."),
                 en=("ALFRED: autonomous escort robot for subway stations",
                     "A multi-robot system that escorts passengers to their destination inside a subway station. Trips across floors work as a relay, with the robot on the next floor taking over at the elevator. The robot tracks the passenger with a marker and matches their walking pace. If it finds a fire, an injured person, or a hazardous object while on patrol, it switches to an emergency response and alerts staff. The system is made up of patrol and escort navigation, depth-camera vision for hazard detection, a multilingual voice kiosk, a monitoring dashboard with a 3D view, and a bridge between ROS and the web. The kiosk has a mode for visually impaired users and its screens change with the robot's state. The dashboard and 3D view can also be opened off site."),
                 zh=("ALFRED：地铁站自主护送机器人",
                     "在地铁站内把乘客送到目的地的多机器人护送系统。需要换楼层时，由目标楼层的机器人在电梯口接手，接力护送。机器人通过标记跟踪乘客，配合对方的步行速度行驶；巡逻中如果发现火灾、伤员或危险物，会进入应急处理并通知管理员。系统包括巡逻与护送行驶、用深度相机发现异常的视觉模块、多语言语音自助终端、监控后台和 3D 监控画面，以及连接 ROS 与 Web 的桥接模块。自助终端带视障模式，画面会随机器人状态切换；监控后台和 3D 监控画面在现场以外也能查看。"),
                 ja=("ALFRED：地下鉄駅の自律走行エスコートロボット",
                     "地下鉄駅で乗客を目的地まで送り届けるマルチロボットのエスコートシステムです。階をまたぐときは、移動先の階のロボットがエレベーターで乗客を引き継ぐリレー方式で案内します。ロボットはマーカーで乗客を追いかけて歩く速さに合わせ、巡回中に火災や負傷者、危険物を見つけると緊急対応に入り、管理者に知らせます。構成は、巡回とエスコートの走行、深度カメラで異常を見つけるビジョン、多言語の音声キオスク、監視ダッシュボードと 3D 監視画面、ROS と Web をつなぐブリッジです。キオスクには視覚障害者モードがあり、ロボットの状態に応じて画面が切り替わります。監視ダッシュボードと 3D 監視画面は現場の外からも見られます。")),
            dict(emoji="🎛️", repo=f"{USER}/robot-teaching-pendant-ui", tags="C# · WinForms · Safety Interlock · JOG · Digital I/O",
                 ko=("DR Pendant Studio: 로봇 티칭펜던트 UI 데모",
                     "산업용 로봇 컨트롤러의 운전 흐름을 참고해 만든 티칭펜던트 UI입니다. 운전 모드 전환, 서보·비상정지 인터록, 좌표계별 JOG 조작, I/O 모니터링, 프로그램 실행을 한 화면에서 다루고, 안전 상태에 따라 조작을 제한합니다."),
                 en=("DR Pendant Studio: robot teach pendant UI demo",
                     "A teach pendant UI modeled on how industrial robot controllers are operated. One screen handles operation mode switching, servo and emergency-stop interlocks, jogging in each coordinate frame, I/O monitoring, and program execution. Controls are restricted depending on the safety state."),
                 zh=("DR Pendant Studio：机器人示教器 UI 演示",
                     "参照工业机器人控制器的操作流程做的示教器界面。运行模式切换、伺服与急停互锁、按坐标系的 JOG 操作、I/O 监控和程序执行都在一个画面里完成，可用的操作会随安全状态受到限制。"),
                 ja=("DR Pendant Studio：ロボットティーチングペンダント UI デモ",
                     "産業用ロボットコントローラーの運転の流れを参考に作ったティーチングペンダント UI です。運転モードの切り替え、サーボと非常停止のインターロック、座標系ごとの JOG 操作、I/O モニタリング、プログラム実行を一画面で扱い、安全状態に応じて操作を制限します。")),
            dict(emoji="📐", repo=f"{USER}/robot-sw-practical-python", tags="Python · Kinematics · Trajectory Planning · Jacobian · Quaternion",
                 ko=("로봇소프트웨어개발기사 실기: 파이썬 예제 쉬운 해설",
                     "실기 예제를 개념, 식, 손계산, 코드 순서로 하나씩 풀어 쓴 해설집입니다. 운동 프로파일, 좌표 변환, 순기구학과 역기구학, 자코비안, 쿼터니언을 직접 그린 그림과 흐름도로 설명합니다."),
                 en=("Robot Software Developer practical exam: Python examples explained",
                     "A study guide that works through the practical exam examples one step at a time: concept, equations, hand calculation, then code. It covers motion profiles, coordinate transforms, forward and inverse kinematics, the Jacobian, and quaternions, with figures and flowcharts I drew myself."),
                 zh=("机器人软件开发技师实操考试：Python 例题详解",
                     "把实操例题按概念、公式、手算、代码的顺序逐一讲清楚的讲解集。运动曲线、坐标变换、正逆运动学、雅可比矩阵和四元数，都配了我自己画的图和流程图。"),
                 ja=("ロボットソフトウェア開発技士 実技：Python 例題のやさしい解説",
                     "実技の例題を、概念、式、手計算、コードの順に一つずつかみ砕いた解説集です。運動プロファイル、座標変換、順運動学と逆運動学、ヤコビアン、クォータニオンを、自分で描いた図とフローチャートで説明しています。")),
        ],
        "minor": [
            ("junsu122/Rokey_turtlebot", {"ko": "TurtleBot 경로 안내 로봇의 음성 키오스크 UI", "en": "Voice kiosk UI for a TurtleBot guide robot", "zh": "TurtleBot 路线引导机器人的语音自助终端 UI", "ja": "TurtleBot 経路案内ロボットの音声キオスク UI"}),
            ("sungyu-sung/a2_mini", {"ko": "TurtleBot4 미니 프로젝트의 이미지 수집 패키지", "en": "Image capture package for a TurtleBot4 mini project", "zh": "TurtleBot4 小型项目的图像采集功能包", "ja": "TurtleBot4 ミニプロジェクトの画像収集パッケージ"}),
        ],
    },
    {
        "title": {"ko": "🏆 AI 모델링 · 경진대회", "en": "🏆 AI Modeling · Competitions", "zh": "🏆 AI 建模 · 竞赛", "ja": "🏆 AI モデリング · コンペ"},
        "lead": {
            "ko": "영상, 이미지, 텍스트, 정형 데이터를 다룬 모델링 작업입니다. 문제와 검증 방법을 먼저 정하고, 한정된 자원 안에서 실험을 돌렸습니다.",
            "en": "Modeling work on video, image, text, and tabular data. Each project starts by pinning down the problem and how to validate it, then runs experiments within limited resources.",
            "zh": "涉及视频、图像、文本和表格数据的建模工作。每个项目都先确定问题和验证方法，再在有限的资源里做实验。",
            "ja": "動画・画像・テキスト・表形式データを扱ったモデリングの取り組みです。どれも問題と検証方法を先に決め、限られたリソースのなかで実験を回しました。",
        },
        "cards": [
            dict(emoji="🚘", repo=f"{USER}/Dacon_AFDA_Challenge", tags="PyTorch · MViTv2 · ResNet · Optical Flow · Offline Code Submission",
                 ko=("DACON AFDA 챌린지: 블랙박스 영상 고의사고 분석 AI",
                     "블랙박스 영상을 보고 재촬영 여부, 충돌과 끼어들기 시점, 자차의 주행 상태를 판단하는 추론 코드를 만들었습니다. 학습한 모델에 움직임을 보고 판단하는 규칙을 함께 썼습니다. 제출 기회가 적어서 한 번에 하나만 바꾸고, 점수가 떨어지면 되돌리는 식으로 조금씩 올렸습니다. 작업은 AI 코딩 에이전트들에게 나눠 맡기고, 방향과 제출은 제가 정했습니다."),
                 en=("DACON AFDA Challenge: AI for analyzing staged accidents in dashcam video",
                     "I built inference code that reads a dashcam video and works out whether it was re-recorded, when the collision and the cut-in happened, and how the ego vehicle was driving. It combines trained models with motion-based rules. Submissions were limited, so I changed one thing at a time and rolled back anything that lowered the score. I split the work among AI coding agents and decided the direction and the submissions myself."),
                 zh=("DACON AFDA 挑战赛：行车记录仪视频蓄意事故分析 AI",
                     "我写了一套推理代码，从行车记录仪视频中判断是否为翻拍、碰撞和加塞发生的时间点，以及本车的行驶状态。方法上把训练好的模型和基于运动的规则结合起来。提交机会很少，所以每次只改一处，分数变差就退回去，一步步把分数提上来。具体工作分给多个 AI 编码代理去做，方向和提交由我来定。"),
                 ja=("DACON AFDA チャレンジ：ドライブレコーダー映像の故意事故分析 AI",
                     "ドライブレコーダー映像から、再撮影かどうか、衝突と割り込みのタイミング、自車の走行状態を判定する推論コードを作りました。学習済みモデルと動きに基づくルールを組み合わせています。提出回数が少なかったので、一度に一か所だけ変え、スコアが下がれば戻すやり方で少しずつ伸ばしました。作業は AI コーディングエージェントに分担させ、方針と提出は自分で判断しました。")),
            dict(emoji="🎞️", repo=f"{USER}/Dacon_RobotWorldModel_ActionVideo", tags="PyTorch · diffusers · Cosmos-Predict · LoRA · Inverse Dynamics Model",
                 ko=("DACON 인하 AI 챌린지: 로봇 미래 행동 영상 생성 (월드 모델)",
                     "첫 프레임과 로봇 관절 행동을 받아 그 뒤의 영상을 만들어 내는 월드 모델 과제입니다. 노트북 GPU 한 대로, 사전학습된 영상 생성 모델이 행동을 조건으로 받도록 미세조정했습니다. 역동역학 모델로 채점하는 자체 평가기와 홀드아웃을 만들고, 판정 기준을 미리 정해 둔 뒤 제출 후보를 골랐습니다."),
                 en=("DACON Inha AI Challenge: generating future robot action video (world model)",
                     "A world model task: given the first frame and the robot's joint actions, generate the video that follows. Working on a single laptop GPU, I fine-tuned a pretrained video generation model with action conditioning. I also built a holdout set and my own scorer based on an inverse dynamics model, and fixed the selection criteria in advance before choosing what to submit."),
                 zh=("DACON 仁荷 AI 挑战赛：机器人未来动作视频生成（世界模型）",
                     "世界模型任务：给定首帧和机器人关节动作，生成接下来的视频。我只用一台笔记本 GPU，对预训练的视频生成模型做了动作条件微调；还用逆动力学模型做了自己的评分器，并划出留出集，先定好判定标准，再挑选提交候选。"),
                 ja=("DACON 仁荷 AI チャレンジ：ロボットの未来行動動画生成（ワールドモデル）",
                     "最初のフレームとロボットの関節行動から、その先の動画を生成するワールドモデルの課題です。ノート PC の GPU 一台で、事前学習済みの動画生成モデルを行動条件付きでファインチューニングしました。逆動力学モデルで採点する自前の評価器とホールドアウトを用意し、判定基準を先に決めてから提出候補を選んでいます。")),
            dict(emoji="🔬", repo=f"{USER}/microstructure-hardness-prediction", tags="PyTorch · GBM · Pretrained Embeddings · CNN · Nested CV · Blending",
                 ko=("합성 미세구조 이미지 경도 예측 해커톤",
                     "합성 미세구조 이미지 한 장으로 경도 값을 예측하는 회귀 과제입니다. 학습 데이터가 적고 이미지 노이즈가 심해서 특징 공학, 사전학습 임베딩, CNN, 앙상블을 나란히 실험했습니다. 모든 모델을 같은 검증 절차로 평가해 교차검증 점수를 믿고 판단할 수 있게 했습니다. 남은 오차가 어디서 오는지도 분석해 보고서로 정리했습니다."),
                 en=("Hardness prediction from synthetic microstructure images (hackathon)",
                     "A regression task that predicts hardness from a single synthetic microstructure image. Training data was scarce and the images were very noisy, so I tried feature engineering, pretrained embeddings, CNNs, and ensembles side by side. Every model followed the same validation protocol, which made the cross-validation scores reliable enough to base decisions on. I also traced where the remaining error came from and wrote it up in a report."),
                 zh=("合成微观组织图像硬度预测黑客松",
                     "根据一张合成微观组织图像预测硬度值的回归任务。训练数据少，图像噪声又大，我把特征工程、预训练嵌入、CNN 和集成方法放在一起并行尝试。所有模型都用同一套验证规范，交叉验证的分数因此靠得住，可以拿来做判断。我还分析了剩余误差的来源，写成了报告。"),
                 ja=("合成微細組織画像の硬さ予測ハッカソン",
                     "合成された微細組織画像一枚から硬さを予測する回帰課題です。学習データが少なく画像のノイズも強かったため、特徴量設計、事前学習埋め込み、CNN、アンサンブルを並行して試しました。すべてのモデルを同じ検証ルールで評価し、交差検証のスコアを判断の根拠にできるようにしています。残った誤差がどこから来るのかも分析し、レポートにまとめました。")),
            dict(emoji="🚢", repo=f"{USER}/vessel_identification_challenge", tags="LightGBM LambdaRank · String Matching · Unicode Normalization · Group CV",
                 ko=("DACON 선박 식별 챌린지",
                     "입항 기록마다 공식 선박 카탈로그에서 같은 선박을 찾아 짝지어야 하는 과제입니다. 선박 이름이 한글 음차, 약어, 오탈자로 적힌 경우가 많아서 발음 키와 편집 거리로 후보를 모았고, 랭킹 모델이 이름, 톤수, 선종, 국적이 얼마나 맞는지 점수를 매기게 했습니다. 제출 결과를 진단에도 써서 행 종류별 정확도를 거꾸로 계산해 냈습니다."),
                 en=("DACON Vessel Identification Challenge",
                     "Each port entry record has to be matched to the same vessel in an official catalog. Names often appear as Korean transliterations, abbreviations, or with typos, so candidates are gathered by phonetic keys and edit distance, and a ranking model scores how well the name, tonnage, vessel type, and flag fit. I also used submissions as a diagnostic, working backward to the accuracy for each record type."),
                 zh=("DACON 船舶识别挑战赛",
                     "要为每条入港记录在官方船舶目录里找到对应的同一艘船。船名常以韩文音译、缩写或带错别字的形式出现，所以先用发音键和编辑距离检索候选，再用排序模型给船名、吨位、船种和国籍的吻合程度打分。我还把提交结果当作诊断手段，反推出各类记录的准确率。"),
                 ja=("DACON 船舶識別チャレンジ",
                     "入港記録ごとに、公式の船舶カタログから同じ船を見つけて対応づける課題です。船名はハングルの音写や略語、誤字で書かれていることが多いので、発音キーと編集距離で候補を集め、ランキングモデルで船名・トン数・船種・国籍がどれだけ合うかを採点しました。提出結果を診断にも使い、行の種類ごとの正解率を逆算しています。")),
            dict(emoji="📈", repo=f"{USER}/Stock_Emotional_Analysis", tags="FinBERT · VADER · LSTM · yfinance · Finnhub API · Pandas",
                 ko=("뉴스·SNS 기반 간접 투자 인사이트 시스템",
                     "뉴스와 영향력 있는 인물의 발언이 주가를 어떻게 움직이는지 살펴본 팀 프로젝트입니다. 뉴스와 트윗을 모아 감정분석을 하고, 각 항목을 그 뒤의 주가 변동과 묶어 학습 데이터를 만든 다음 시계열 모델을 학습시켰습니다. 기업명을 넣으면 최신 뉴스의 감정과 조언을 보여 주는 웹 화면도 있습니다."),
                 en=("News and social media driven investment insight system",
                     "A team project on how news and statements by influential people move stock prices. We collected news and tweets, ran sentiment analysis, paired each item with the price movement that came after it to build training data, and trained a time-series model. There is also a web page where you enter a company name and see the sentiment of its latest news along with advice."),
                 zh=("基于新闻与社交媒体的间接投资洞察系统",
                     "研究新闻和有影响力人物的言论如何影响股价的团队项目。我们采集新闻和推文做情感分析，把每条内容和之后的股价变动对应起来构建训练数据，再训练时间序列模型。另外还有一个网页，输入公司名称就能看到最新新闻的情感倾向和建议。"),
                 ja=("ニュース・SNS に基づく間接投資インサイトシステム",
                     "ニュースや影響力のある人物の発言が株価をどう動かすかを調べたチームプロジェクトです。ニュースとツイートを集めて感情分析を行い、それぞれをその後の株価変動と結びつけて学習データを作り、時系列モデルを学習しました。企業名を入れると最新ニュースの感情と助言を表示する Web 画面もあります。")),
            dict(emoji="🕵️", repo=f"{USER}/2025_SW_Centered_AI_Division", tags="Transformers · RoBERTa · XGBoost · LightGBM · Korean NLP",
                 ko=("생성형 AI 텍스트 판별 챌린지",
                     "한 문단을 사람이 썼는지 생성형 AI가 썼는지 가려내는 한국어 과제입니다. 라벨은 글 전체에 붙어 있는데 평가는 문단별로 해서, 문서와 문단을 계층으로 나눠 모델링했습니다. 한국어에 맞춘 특징을 만들고, 트랜스포머와 부스팅 모델을 앙상블했습니다."),
                 en=("Generative AI text detection challenge",
                     "A Korean-language task: decide whether a paragraph was written by a person or by generative AI. Training labels cover whole documents, but evaluation is per paragraph. I handled that mismatch with hierarchical document-and-paragraph modeling, Korean-specific features, and an ensemble of transformer and boosting models."),
                 zh=("生成式 AI 文本判别挑战赛",
                     "判断一段韩语文字是人写的还是生成式 AI 写的。训练标签只标在整篇文章上，评测却按段落进行，我用文档和段落两层的层次建模来处理这个差异，同时做了针对韩语的特征，并把 Transformer 和提升树模型做成集成。"),
                 ja=("生成 AI テキスト判別チャレンジ",
                     "ある段落を人が書いたのか生成 AI が書いたのかを見分ける、韓国語の課題です。学習ラベルは文章全体に付いているのに、評価は段落単位で行われます。このずれには文書と段落の階層モデリングで対応し、韓国語向けの特徴量を作って、トランスフォーマーとブースティングのアンサンブルを組みました。")),
        ],
        "minor": [
            (f"{USER}/hidden_letters_prediction", {"ko": "숨은 글자 이미지 분류와 GPU 학습 파이프라인 최적화", "en": "Hidden letter image classification and GPU training pipeline tuning", "zh": "隐藏字母图像分类与 GPU 训练流水线优化", "ja": "隠れ文字の画像分類と GPU 学習パイプラインの最適化"}),
        ],
    },
    {
        "title": {"ko": "🧠 AI 서비스 · 웹 풀스택", "en": "🧠 AI Services · Full-Stack Web", "zh": "🧠 AI 服务 · 全栈 Web", "ja": "🧠 AI サービス · フルスタック Web"},
        "lead": {
            "ko": "LLM을 실제 서비스에 붙이고 백엔드, 프런트엔드, 데이터베이스, 배포까지 연결한 프로젝트입니다.",
            "en": "LLMs put to work in real services, with the backend, frontend, database, and deployment connected end to end.",
            "zh": "把 LLM 放进实际服务，并把后端、前端、数据库和部署连起来的项目。",
            "ja": "LLM を実際のサービスに組み込み、バックエンド、フロントエンド、データベース、デプロイまでつないだプロジェクトです。",
        },
        "cards": [
            dict(emoji="🌏", repo=f"{USER}/TravelAIPlatform", tags="React · Tailwind CSS · AWS Lambda · API Gateway · DynamoDB · Cognito · Gemini API · Amadeus · Mapbox",
                 video="https://youtu.be/RzQJm9uAX0c",
                 ko=("Wind Road: AI 맞춤형 여행 일정 생성 플랫폼",
                     "팀 프로젝트로 만든 서버리스 플랫폼입니다. 여행 스타일, 기간, 인원, 항공편, 숙소를 입력하면 AI가 실제 장소와 이동 시간을 따져 일정을 짜 줍니다. 항공편과 호텔은 외부 API로 검색하고, 일정은 지도 위에 보여 주며 계정별로 저장합니다. 같은 백엔드를 쓰는 모바일 앱도 함께 만들었습니다."),
                 en=("Wind Road: AI-powered personalized travel itinerary platform",
                     "A serverless platform built as a team project. You enter your travel style, dates, party size, flights, and lodging, and AI plans an itinerary around real places and travel times. Flight and hotel search come from external APIs, itineraries are shown on a map, and plans are saved to each account. The team also built a mobile app on the same backend."),
                 zh=("Wind Road：AI 定制旅行行程生成平台",
                     "团队开发的无服务器平台：输入旅行风格、时间、人数、航班和住宿，AI 会结合真实地点和路上所需的时间排出行程。航班和酒店搜索接入了外部 API，行程显示在地图上，并按账号保存。团队还在同一后端上开发了配套的移动应用。"),
                 ja=("Wind Road：AI によるオーダーメイド旅行日程生成プラットフォーム",
                     "チームで開発したサーバーレスのプラットフォームです。旅行のスタイル、期間、人数、航空便、宿を入力すると、AI が実在の場所と移動時間を踏まえて日程を組みます。航空便とホテルの検索は外部 API と連携し、日程は地図上に表示してアカウントごとに保存します。同じバックエンドを使うモバイルアプリも一緒に開発しました。")),
            dict(emoji="🚗", repo=f"{USER}/BlackBox", tags="FastAPI · AWS Bedrock Knowledge Base · AWS Lambda · React · Tailwind CSS",
                 ko=("BlackBox: 도로교통 규정 RAG 챗봇",
                     "팀 프로젝트로 만든 RAG 챗봇입니다. 도로교통 규정을 물어보면 찾아낸 근거와 함께 답합니다. API는 Knowledge Base 검색 결과와 LLM 답변을 같이 돌려주고, API 서버는 서버리스 함수로 옮겼습니다."),
                 en=("BlackBox: RAG chatbot for road traffic regulations",
                     "A RAG chatbot built as a team project. Ask about road traffic regulations and it answers with the sources it retrieved. The API returns the Knowledge Base search results together with the LLM's answer, and the API server runs as a serverless function."),
                 zh=("BlackBox：道路交通法规 RAG 聊天机器人",
                     "团队开发的 RAG 聊天机器人，问到道路交通法规时，会附上检索到的依据来回答。API 会把 Knowledge Base 的检索结果和 LLM 的回答一起返回，API 服务器已经迁移到无服务器函数上。"),
                 ja=("BlackBox：道路交通規定の RAG チャットボット",
                     "道路交通の規定について質問すると、検索で見つけた根拠を添えて答える RAG チャットボットで、チームで開発しました。Knowledge Base の検索結果と LLM の回答をまとめて返す API を作り、API サーバーはサーバーレス関数に移しました。")),
            dict(emoji="📰", repo=f"{USER}/ROKEY_news", tags="FastAPI · SQLAlchemy · PostgreSQL · React + TypeScript · Gemini API · GitHub Actions · Render",
                 ko=("Rokey News: 뉴스 요약·감성 분석 웹 서비스",
                     "뉴스를 모아 LLM으로 요약하고 긍정·부정을 분석해 붙인 뒤, 웹에서 검색하고 걸러 볼 수 있게 만든 서비스입니다. 백엔드, 프런트엔드, DB 마이그레이션, CI/CD, 클라우드 배포까지 혼자 연결했습니다."),
                 en=("Rokey News: news summary and sentiment analysis web service",
                     "The service collects news, adds an LLM summary and a positive or negative sentiment label, and lets you search and filter on the web. I wired together the backend, frontend, database migrations, CI/CD, and cloud deployment on my own."),
                 zh=("Rokey News：新闻摘要与情感分析 Web 服务",
                     "采集新闻，用 LLM 生成摘要并判断正负面，再让用户在网页上搜索和筛选。后端、前端、数据库迁移、CI/CD 和云端部署都是我一个人连起来的。"),
                 ja=("Rokey News：ニュース要約・感情分析 Web サービス",
                     "ニュースを集め、LLM で要約とポジティブ・ネガティブの判定を付けて、Web 上で検索や絞り込みができるようにしたサービスです。バックエンド、フロントエンド、DB マイグレーション、CI/CD、クラウドへのデプロイまで一人でつなぎました。")),
            dict(emoji="🧸", repo=f"{USER}/Reaction", tags="React · Node.js · Express · SQLite · OpenAI API · JWT",
                 ko=("ReactionAI: 감정 일기 분석 AI",
                     "그날의 감정을 일기로 쓰면 AI가 읽고 분석해 돌려주는 웹 서비스입니다. 팀 프로젝트였지만 회원가입과 토큰 인증, 일기 작성과 기록 보기, LLM 답변 생성까지 구현은 거의 제가 맡았습니다."),
                 en=("ReactionAI: AI that analyzes an emotion diary",
                     "Write a diary entry about how you felt today and the AI sends back an analysis. It was a team project, but I wrote nearly all of it: sign-up with token-based authentication, diary writing and history, and LLM-generated responses."),
                 zh=("ReactionAI：情绪日记分析 AI",
                     "把当天的心情写成日记，AI 会读完后给出分析的 Web 服务。虽然是团队项目，但注册和基于令牌的认证、写日记和查看历史记录以及 LLM 回复生成，几乎都由我实现。"),
                 ja=("ReactionAI：感情日記を分析する AI",
                     "その日の気持ちを日記に書くと、AI が読んで分析を返してくれる Web サービスです。チームプロジェクトでしたが、会員登録とトークン認証、日記の作成と履歴の閲覧、LLM による返答の生成まで、実装はほぼ私が担当しました。")),
            dict(emoji="🎓", repo=f"{USER}/ROKEY_python_pro_miniproject_01", tags="Django REST Framework · Simple JWT · PostgreSQL · React + TypeScript · Render",
                 ko=("Py-SMS: 학생 관리 시스템",
                     "학생, 과목, 수강, 성적을 관리하고 대시보드와 분석 API를 제공하는 시스템입니다. 커스텀 사용자 모델과 JWT 인증, 통계 API, 프런트엔드 화면, 배포 구성을 구현했습니다."),
                 en=("Py-SMS: student management system",
                     "A system that manages students, courses, enrollments, and grades, with a dashboard and analytics APIs. I implemented a custom user model with JWT authentication, the statistics APIs, the frontend, and the deployment setup."),
                 zh=("Py-SMS：学生管理系统",
                     "管理学生、课程、选课和成绩，并提供仪表盘和分析 API 的系统。实现了自定义用户模型与 JWT 认证、统计 API、前端界面和部署配置。"),
                 ja=("Py-SMS：学生管理システム",
                     "学生、科目、履修、成績を管理し、ダッシュボードと分析 API を備えたシステムです。カスタムユーザーモデルと JWT 認証、統計 API、フロントエンド画面、デプロイ構成を実装しました。")),
            dict(emoji="📚", repo=f"{USER}/Library", tags="React · Ant Design · Node.js · Express · MySQL",
                 ko=("도서관 관리 시스템",
                     "이용자용 화면과 직원용 화면이 따로 있는 도서관 관리 시스템입니다. 도서 등록과 검색, 대출과 반납, 연체, 콘텐츠, 리뷰, 공급업체가 서로 얽힌 관계형 데이터 모델을 설계하고 화면까지 구현했습니다."),
                 en=("Library management system",
                     "A library management system with separate sides for patrons and staff. I designed a relational data model covering books, loans and returns, overdue items, content, reviews, and suppliers, and implemented it all the way up to the screens."),
                 zh=("图书馆管理系统",
                     "读者和工作人员各用一套界面的图书馆管理系统。设计了把图书登记与检索、借还、逾期、内容、评论和供应商等实体关联起来的关系型数据模型，并一直实现到界面。"),
                 ja=("図書館管理システム",
                     "利用者と職員がそれぞれの画面を使う図書館管理システムです。図書の登録と検索、貸出と返却、延滞、コンテンツ、レビュー、取引先が絡み合うリレーショナルデータモデルを設計し、画面まで実装しました。")),
        ],
        "minor": [
            (f"{USER}/WebFrameWork2_Final_Subject", {"ko": "Spring Boot · Spring Security · JPA로 만든 역할별 상품 관리", "en": "Role-based product management with Spring Boot, Spring Security, and JPA", "zh": "基于 Spring Boot、Spring Security 和 JPA 的按角色商品管理", "ja": "Spring Boot・Spring Security・JPA によるロール別商品管理"}),
        ],
    },
]

STUDY = {
    "title": {"ko": "📓 학습 기록", "en": "📓 Study Notes", "zh": "📓 学习记录", "ja": "📓 学習記録"},
    "items": [
        (f"{USER}/MLbasic", {"ko": "머신러닝 기초(분류 평가, 앙상블, 하이퍼파라미터 튜닝)", "en": "Machine learning basics (classification metrics, ensembles, hyperparameter tuning)", "zh": "机器学习基础（分类评估、集成、超参数调优）", "ja": "機械学習の基礎（分類評価、アンサンブル、ハイパーパラメータ調整）"}),
        (f"{USER}/DeepL01", {"ko": "딥러닝 기초(PyTorch, CNN, LSTM, 전이학습)", "en": "Deep learning basics (PyTorch, CNN, LSTM, transfer learning)", "zh": "深度学习基础（PyTorch、CNN、LSTM、迁移学习）", "ja": "深層学習の基礎（PyTorch、CNN、LSTM、転移学習）"}),
        (f"{USER}/DLCV", {"ko": "컴퓨터 비전(객체 검출과 인스턴스 분할 모델 계열)", "en": "Computer vision (object detection and instance segmentation model families)", "zh": "计算机视觉（目标检测与实例分割模型系列）", "ja": "コンピュータビジョン（物体検出とインスタンスセグメンテーションのモデル群）"}),
    ],
}

STACK = [
    ({"ko": "🦿 Robotics & Simulation", "en": "🦿 Robotics & Simulation", "zh": "🦿 机器人与仿真", "ja": "🦿 ロボティクス & シミュレーション"}, "badges", [
        ("ROS_2", "22314E", "ros"), ("Nav2", "22314E", "ros"), ("NVIDIA_Isaac_Sim", "76B900", "nvidia"), ("MuJoCo", "0B5394", ""),
        ("Doosan_M0609", "0067AC", ""), ("Intel_RealSense", "0071C5", "intel"), ("TurtleBot4", "22314E", "ros")]),
    ({"ko": "🧠 AI Models & APIs", "en": "🧠 AI Models & APIs", "zh": "🧠 AI 模型与 API", "ja": "🧠 AI モデル & API"}, "badges", [
        ("YOLO", "111F68", ""), ("Reinforcement_Learning_(PPO)", "EE4C2C", "pytorch"), ("Diffusion_·_LoRA", "7B61FF", ""),
        ("Whisper", "000000", "openai"), ("Google_Gemini", "8E75B2", "googlegemini"), ("OpenAI", "412991", "openai"),
        ("Hugging_Face", "FFD21E", "huggingface"), ("AWS_Bedrock_·_RAG", "232F3E", "amazonwebservices"), ("LightGBM_·_XGBoost", "2E8B57", "")]),
    ({"ko": "💬 Languages", "en": "💬 Languages", "zh": "💬 编程语言", "ja": "💬 言語"}, "icons", "py,cpp,cs,java,js,ts"),
    ({"ko": "🎨 Frontend", "en": "🎨 Frontend", "zh": "🎨 前端", "ja": "🎨 フロントエンド"}, "icons", "react,vite,tailwind,html,css"),
    ({"ko": "⚙️ Backend & APIs", "en": "⚙️ Backend & APIs", "zh": "⚙️ 后端与 API", "ja": "⚙️ バックエンド & API"}, "icons", "nodejs,express,fastapi,django,spring"),
    ({"ko": "📊 AI / ML / Data", "en": "📊 AI / ML / Data", "zh": "📊 AI / ML / 数据", "ja": "📊 AI / ML / データ"}, "icons", "pytorch,tensorflow,opencv,sklearn"),
    ({"ko": "🗄 Databases", "en": "🗄 Databases", "zh": "🗄 数据库", "ja": "🗄 データベース"}, "icons", "mysql,postgres,sqlite,dynamodb,supabase"),
    ({"ko": "☁️ Cloud / DevOps / Tools", "en": "☁️ Cloud / DevOps / Tools", "zh": "☁️ 云 / DevOps / 工具", "ja": "☁️ クラウド / DevOps / ツール"}, "icons", "aws,firebase,docker,git,github,githubactions,linux,bash,vscode"),
]


def lang_hint():
    hint = "Click a language to expand · 언어를 눌러 펼치세요 · 点击语言展开 · 言語をクリックして展開"
    return f'<p align="center">\n  🌐 <b>{" · ".join(LANG_NAMES[l] for l in LANGS)}</b><br />\n  <sub>{hint}</sub>\n</p>'


def badge(label, color, logo):
    logo_part = f"&logo={logo}&logoColor=white" if logo else "&logoColor=white"
    if label == "Hugging_Face":
        logo_part = "&logo=huggingface&logoColor=black"
    label = quote(label, safe="_()")
    return f'  <img src="https://img.shields.io/badge/{label}-{color}?style=for-the-badge{logo_part}" />'


BANNER_FONTS = {
    "en": "'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif",
    "ko": "'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', 'Noto Sans CJK KR', 'Segoe UI', sans-serif",
    "zh": "'PingFang SC', 'Microsoft YaHei', 'Noto Sans SC', 'Noto Sans CJK SC', 'Segoe UI', sans-serif",
    "ja": "'Hiragino Sans', 'Yu Gothic', 'Meiryo', 'Noto Sans JP', 'Noto Sans CJK JP', 'Segoe UI', sans-serif",
}


def banner_path(lang):
    return f"assets/portfolio-{lang}.svg"


def banner_svg(lang):
    """포트폴리오 사이트로 가는 큰 배너(SVG)를 만든다. 색은 머리말 물결과 같은 그라데이션을 쓴다."""
    domain = PORTFOLIO_URL.split("://", 1)[-1].rstrip("/")
    stops = "\n".join(
        f'      <stop offset="{int(p) / 100:g}" stop-color="#{c}"/>'
        for p, c in (s.split(":") for s in GRADIENT.split(","))
    )
    font = BANNER_FONTS[lang]
    spacing = "3" if lang == "en" else "1"
    langs = " · ".join(LANG_NAMES[l] for l in LANGS)
    label, sub, cta = T["banner_label"][lang], T["banner_sub"][lang], T["banner_cta"][lang]
    # 버튼: 흰 알약 모양 + 오른쪽 보라색 원 안의 화살표
    bx, by, bw, bh = 616, 66, 232, 60
    cx, cy = bx + bw - 32, by + bh // 2
    tx = bx + (bw - 52) // 2
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xml:lang="{lang}" width="880" height="200" viewBox="0 0 880 200" role="img" aria-labelledby="t">
  <title id="t">{T['portfolio_link'][lang]}: {domain}</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
{stops}
    </linearGradient>
    <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/>
      <stop offset="0.5" stop-color="#fff" stop-opacity="0.28"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="card"><rect width="880" height="200" rx="24"/></clipPath>
    <filter id="sh" x="-30%" y="-30%" width="160%" height="180%">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#000" flood-opacity="0.28"/>
    </filter>
  </defs>
  <g clip-path="url(#card)">
    <rect width="880" height="200" fill="url(#bg)"/>
    <rect width="880" height="200" fill="#0d1117" opacity="0.22"/>
    <circle cx="830" cy="-10" r="130" fill="#fff" opacity="0.08"/>
    <circle cx="560" cy="230" r="110" fill="#fff" opacity="0.06"/>
    <rect x="-300" y="-60" width="160" height="320" fill="url(#shine)" transform="skewX(-20)">
      <animate attributeName="x" values="-300;1150;1150" keyTimes="0;0.45;1" dur="5s" repeatCount="indefinite"/>
    </rect>
  </g>
  <g filter="url(#sh)">
    <circle cx="96" cy="100" r="50" fill="#fff"/>
  </g>
  <g transform="translate(96 100)" fill="none" stroke="#6439F7" stroke-width="3.5" stroke-linecap="round">
    <circle r="26"/>
    <ellipse rx="11" ry="26"/>
    <path d="M-26 0H26M-22.5 -13H22.5M-22.5 13H22.5"/>
  </g>
  <g font-family="{font}" fill="#fff">
    <text x="174" y="62" font-size="16" font-weight="700" letter-spacing="{spacing}" opacity="0.9">{label}</text>
    <text x="172" y="116" font-size="48" font-weight="800">{domain}</text>
    <text x="174" y="152" font-size="18" opacity="0.92">{sub}</text>
  </g>
  <rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="{bh // 2}" fill="none" stroke="#fff" stroke-width="2">
    <animate attributeName="x" values="{bx};{bx - 10}" dur="2s" repeatCount="indefinite"/>
    <animate attributeName="y" values="{by};{by - 10}" dur="2s" repeatCount="indefinite"/>
    <animate attributeName="width" values="{bw};{bw + 20}" dur="2s" repeatCount="indefinite"/>
    <animate attributeName="height" values="{bh};{bh + 20}" dur="2s" repeatCount="indefinite"/>
    <animate attributeName="rx" values="{bh // 2};{bh // 2 + 10}" dur="2s" repeatCount="indefinite"/>
    <animate attributeName="stroke-opacity" values="0.8;0" dur="2s" repeatCount="indefinite"/>
  </rect>
  <g filter="url(#sh)">
    <rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="{bh // 2}" fill="#fff"/>
  </g>
  <text x="{tx}" y="{cy + 7}" text-anchor="middle" font-family="{font}" font-size="20" font-weight="700" fill="#6439F7">{cta}</text>
  <circle cx="{cx}" cy="{cy}" r="21" fill="#6439F7"/>
  <g transform="translate({cx} {cy})">
    <path d="M-8 0H8M2 -6.5L8 0L2 6.5" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
      <animateTransform attributeName="transform" type="translate" values="-2 0;3 0;-2 0" dur="1.4s" repeatCount="indefinite"/>
    </path>
  </g>
  <text x="{bx + bw // 2}" y="158" text-anchor="middle" font-family="{BANNER_FONTS['ko']}" font-size="13" fill="#fff" opacity="0.85">{langs}</text>
</svg>
"""


def banner(lang):
    """README에 넣는 배너 링크 한 줄."""
    alt = f"{T['portfolio_link'][lang]}: {PORTFOLIO_URL.split('://', 1)[-1]}"
    # 상대 경로 대신 main 브랜치의 raw 주소를 쓴다. 프로필 페이지에서도 확실히 보이게 하려고(스네이크 SVG와 같은 방식).
    src = f"https://raw.githubusercontent.com/{USER}/{USER}/main/{banner_path(lang)}"
    return f'<p align="center">\n  <a href="{PORTFOLIO_URL}"><img src="{src}" width="100%" alt="{alt}" /></a>\n</p>'


def lang_block(lang):
    """한 언어의 소개와 프로젝트 설명을 접이식 블록으로 만든다."""
    o = ["<details open>" if lang == DEFAULT_LANG else "<details>",
         f"<summary><b>🌐 {LANG_NAMES[lang]}</b></summary>", "",
         f'<h3 align="center"><i>"{T["tagline"][lang]}"</i></h3>', ""]
    # 공통 영역 맨 위에 같은 언어(SHARED) 배너가 이미 있으므로 그 언어 블록에서는 빼고, 나머지 언어 블록에 각자 언어 배너를 넣는다.
    if lang != SHARED:
        o += [banner(lang), ""]
    o += [f"## {T['about_h'][lang]}", ""]
    o += [f"- {line}" for line in T["about"][lang]]
    o += ["", f"## {T['certs_h'][lang]}", ""]
    o += ["| " + " | ".join(T["certs_cols"][lang]) + " |", "|---|---|---|"]
    o += [f"| {c['name'][lang]} | {c['issuer'][lang]} | {c['date']} |" for c in CERTS]
    o += ["", T["certs_note"][lang].format(url=f"{PORTFOLIO_URL}/{lang}#certifications")]
    o += ["", f"## {T['projects_h'][lang]}", ""]
    for sec in SECTORS:
        o += [f"### {sec['title'][lang]}", "", f"> {sec['lead'][lang]}", ""]
        for c in sec["cards"]:
            title, desc = c[lang]
            o.append(f"#### {c['emoji']} [{title}](https://github.com/{c['repo']})")
            o.append(desc)
            if c.get("video"):
                o.append("")
                o.append(f"[{T['demo'][lang]}]({c['video']})")
            if c.get("extra"):
                repo, label = c["extra"]
                o.append("")
                o.append(f"↳ [{label[lang]}](https://github.com/{repo})")
            o.append("")
            o.append(" · ".join(f"`{t.strip()}`" for t in c["tags"].split(" · ")))
            o.append("")
        if sec.get("minor"):
            items = " · ".join(f"[{label[lang]}](https://github.com/{repo})" for repo, label in sec["minor"])
            o.append(f"{T['more'][lang]}{T['colon'][lang]}{items}")
            o.append("")
    o += [f"### {STUDY['title'][lang]}", ""]
    for repo, label in STUDY["items"]:
        o.append(f"- [{repo.split('/')[1]}](https://github.com/{repo}){T['colon'][lang]}{label[lang]}")
    o += ["", "</details>", ""]
    return o


def build():
    o = []
    o.append(f'<img src="https://capsule-render.vercel.app/api?type=waving&color={GRADIENT}&height=100&section=header&text=&fontSize=0" width="100%" />')
    o.append("")
    o.append(f'<p align="center">\n  <img src="https://github.com/{USER}.png" width="160" alt="{USER}" />\n</p>')
    o.append("")
    o.append(f'<h1 align="center">🤖 {USER} | Physical AI Engineer 🦾</h1>')
    o.append("")
    o.append('<p align="center">\n  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&size=20&pause=1000&center=true&vCenter=true&width=700&lines=Physical+AI+Engineer;Robotics+%C3%97+AI;Embodied+AI+%C2%B7+Cobot+Control+%C2%B7+Reinforcement+Learning;AI+Modeling+%C2%B7+LLM+Services+%C2%B7+Full-Stack+Web" />\n</p>')
    o.append("")
    o.append(f'<p align="center">\n  <img src="https://komarev.com/ghpvc/?username={USER}&label=Profile%20views&color=0e75b6&style=flat" />\n  <img src="https://img.shields.io/github/followers/{USER}?label=Followers&style=social" />\n  <img src="https://img.shields.io/github/stars/{USER}?label=Stars&style=social" />\n</p>')
    o.append("")
    o.append(banner(SHARED))
    o += ["", "---", "", lang_hint(), ""]
    for lang in LANGS:
        o += lang_block(lang)
    o += ["---", "", f"## {T['stack_h'][SHARED]}", ""]
    for title, kind, data in STACK:
        o.append(f"### {title[SHARED]}")
        o.append('<p align="center">')
        if kind == "badges":
            o += [badge(*b) for b in data]
        else:
            o.append(f'  <img src="https://skillicons.dev/icons?i={data}" height="48" />')
        o += ["</p>", ""]
    # 활동 그래프는 외부 서비스 대신 scripts/activity_graph.py가 Actions에서 만들어 output 브랜치에 올린 SVG를 쓴다.
    out = f"https://raw.githubusercontent.com/{USER}/{USER}/output"
    o += ["---", "", "## 🔥 Activity Graph", '<div align="center">', "  <picture>",
          f'    <source media="(prefers-color-scheme: dark)" srcset="{out}/activity-graph-dark.svg" />',
          f'    <source media="(prefers-color-scheme: light)" srcset="{out}/activity-graph.svg" />',
          f'    <img alt="{USER} contribution activity graph" src="{out}/activity-graph.svg" width="100%" />',
          "  </picture>", "</div>",
          "", "---", "", "## 🐍 Contribution Snake", '<div align="center">', "  <picture>",
          f'    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/{USER}/{USER}/output/github-contribution-grid-snake-dark.svg" />',
          f'    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/{USER}/{USER}/output/github-contribution-grid-snake.svg" />',
          f'    <img alt="github contribution snake animation" src="https://raw.githubusercontent.com/{USER}/{USER}/output/github-contribution-grid-snake.svg" />',
          "  </picture>", "</div>", "", "---", "",
          f"## {T['links_h'][SHARED]}",
          f"- 🗂️ [{T['portfolio_link'][SHARED]}: {PORTFOLIO_URL.split('://', 1)[-1]}]({PORTFOLIO_URL})",
          f"- 🐙 [GitHub](https://github.com/{USER})",
          f"- 🎬 [{T['demo_link'][SHARED]}](https://youtu.be/RzQJm9uAX0c)",
          "<!-- LinkedIn 링크는 준비되면 scripts/build_readme.py에서 추가 -->",
          "", "---", "", f"## {T['contact_h'][SHARED]}",
          "📧 **Email**: herofactorycjw1998@gmail.com  ", T["contact"][SHARED], "", "---", "",
          f'<p align="center">\n  <img src="https://capsule-render.vercel.app/api?type=rect&color={GRADIENT}&height=40&section=footer&text=&fontSize=0" width="100%"/>\n</p>', ""]
    return "\n".join(o)


if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    for lang in LANGS:
        with open(os.path.join(ROOT, banner_path(lang)), "w", encoding="utf-8") as f:
            f.write(banner_svg(lang))
    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as f:
        f.write(build())
    print("wrote README.md and assets/portfolio-*.svg")
