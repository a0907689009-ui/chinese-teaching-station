
import streamlit as st

st.set_page_config(
    page_title="華語文化情境教學生成器",
    page_icon="🌏",
    layout="wide"
)

st.title("🌏 華語文化情境教學生成器")
st.caption("將文化主題轉化為華語課堂中的溝通情境、角色扮演與跨文化活動。")

st.info("文化教學應避免刻板印象。不同地區、世代與個人可能有不同經驗，請將生成內容視為教學草案，並依實際情況確認。")

st.subheader("一、設定課程資訊")

col1, col2 = st.columns(2)

with col1:
    level = st.selectbox(
        "學生華語程度",
        ["初級", "中級", "高級"]
    )

    culture = st.selectbox(
        "文化主題",
        [
            "飲食文化",
            "節慶與習俗",
            "日常生活與禮儀",
            "家庭與人際關係",
            "交通與生活方式",
            "校園文化",
            "購物與消費",
            "其他"
        ]
    )

    region = st.text_input(
        "文化或地區",
        placeholder="例如：台灣、越南、日本、不同華語社群"
    )

with col2:
    scenario = st.selectbox(
        "教學情境",
        [
            "第一次見面",
            "朋友聊天",
            "餐廳點餐",
            "市場購物",
            "參加節慶活動",
            "拜訪朋友",
            "校園交流",
            "文化差異討論",
            "自行設定"
        ]
    )

    duration = st.selectbox(
        "活動時間",
        ["10分鐘", "15分鐘", "20分鐘", "30分鐘", "45分鐘"]
    )

    group_size = st.selectbox(
        "分組方式",
        ["兩人一組", "三人一組", "四人一組", "全班活動"]
    )

st.subheader("二、教學目標與語言內容")

topic = st.text_input(
    "具體文化主題",
    placeholder="例如：台灣水果市場的購物方式"
)

goal = st.text_area(
    "教學目標",
    placeholder="例如：學生能用華語詢問價格、表達喜好，並理解不同地區的購物習慣。",
    height=90
)

vocabulary = st.text_area(
    "目標生詞",
    placeholder="例如：水果、價格、便宜、喜歡、多少",
    height=80
)

patterns = st.text_area(
    "目標語法或句型",
    placeholder="例如：這個多少錢？、我比較喜歡……、因為……所以……",
    height=80
)

extra = st.text_area(
    "其他需求或文化注意事項（選填）",
    placeholder="例如：希望呈現不同人的經驗，不要把單一習慣說成所有人的共同習慣。"
)

if st.button("✨ 生成文化情境教學活動", type="primary"):
    if not topic.strip() or not region.strip():
        st.warning("請先填寫具體文化主題與文化或地區！")
    else:
        st.success("文化情境教學活動已生成！")

        st.subheader("三、課程基本資料")
        st.write(f"**文化或地區：** {region}")
        st.write(f"**文化類別：** {culture}")
        st.write(f"**具體主題：** {topic}")
        st.write(f"**學生程度：** {level}")
        st.write(f"**教學情境：** {scenario}")
        st.write(f"**活動時間：** {duration}")
        st.write(f"**分組方式：** {group_size}")

        st.subheader("四、情境任務設計")

        if scenario == "自行設定":
            situation = "教師依照主題設定生活化的溝通情境，讓學生扮演不同角色。"
        elif scenario == "餐廳點餐":
            situation = "學生扮演顧客與服務人員，練習點餐、詢問內容與表達需求。"
        elif scenario == "市場購物":
            situation = "學生扮演買家與攤商，練習詢價、選擇商品與表達喜好。"
        elif scenario == "文化差異討論":
            situation = "學生分享自己熟悉的生活經驗，並比較不同文化情境中的相似與差異。"
        elif scenario == "參加節慶活動":
            situation = "學生扮演活動參與者，互相介紹節慶活動與個人經驗。"
        elif scenario == "拜訪朋友":
            situation = "學生練習拜訪朋友時的問候、邀請、回應與日常互動。"
        elif scenario == "校園交流":
            situation = "學生扮演來自不同背景的同學，分享校園生活與學習經驗。"
        else:
            situation = "學生依照指定情境進行對話，練習提出問題、回應與表達個人想法。"

        st.write(situation)

        st.subheader("五、角色扮演活動")

        st.markdown("""
**角色 A：情境引導者**
- 主動開啟對話。
- 提出與文化主題相關的問題。
- 分享自己的生活經驗。

**角色 B：情境參與者**
- 回應對方的問題。
- 表達自己的想法與感受。
- 詢問對方的經驗與看法。
""")

        st.subheader("六、華語對話範例")

        dialogue = f"""
A：你好！我想和你聊聊「{topic}」。
B：好啊！你想知道什麼呢？
A：在{region}，大家通常怎麼看待這個主題？
B：每個人的經驗可能不太一樣。以我的經驗來說，……
A：原來如此！那你自己最喜歡的是什麼？
B：我比較喜歡……，因為……
A：謝謝你的分享！我也想分享我的經驗。
"""
        st.text_area("參考對話", dialogue, height=200)

        st.subheader("七、語言練習")

        st.write(f"**目標生詞：** {vocabulary if vocabulary else '教師可自行補充。'}")
        st.write(f"**目標句型：** {patterns if patterns else '教師可自行補充。'}")

        st.markdown("""
學生練習任務：
1. 使用至少三個目標生詞進行對話。
2. 使用目標句型表達自己的想法。
3. 向同伴提出至少一個延伸問題。
""")

        st.subheader("八、跨文化討論問題")

        questions = [
            f"你對「{topic}」有什麼生活經驗？",
            f"你熟悉的文化或地區，在這個主題上有哪些不同做法？",
            "這些差異可能受到哪些生活環境或個人經驗影響？",
            "我們可以如何尊重不同的選擇與生活方式？"
        ]

        for i, question in enumerate(questions, 1):
            st.write(f"{i}. {question}")

        st.subheader("九、教師教學流程")

        steps = [
            ("暖身引導", "展示圖片或提出生活問題，讓學生分享已有經驗。"),
            ("主題介紹", "介紹文化背景，提醒學生不同個人可能有不同經驗。"),
            ("語言準備", "帶領學生熟悉目標生詞與句型。"),
            ("情境演練", "依分組方式進行角色扮演與任務活動。"),
            ("分享討論", "邀請學生分享觀察，進行跨文化交流。"),
            ("課堂回饋", "整理語言學習成果與文化理解。")
        ]

        for title, description in steps:
            st.markdown(f"**{title}：** {description}")

        st.subheader("十、教師備課提醒")
        st.write("1. 文化介紹應有適當資料來源，避免只憑印象下結論。")
        st.write("2. 鼓勵學生分享個人經驗，不要求任何人代表整個文化。")
        st.write("3. 使用符合學生程度的生詞與句型。")
        st.write("4. 尊重不同文化背景與個人選擇。")

        summary = f"""
華語文化情境教學設計

文化或地區：{region}
文化類別：{culture}
具體主題：{topic}
學生程度：{level}
教學情境：{scenario}
活動時間：{duration}
分組方式：{group_size}

教學目標：
{goal}

目標生詞：
{vocabulary}

目標語法或句型：
{patterns}

情境任務：
{situation}

其他需求：
{extra}

跨文化討論：
{chr(10).join(questions)}
"""
        st.subheader("十一、教學設計摘要")
        st.text_area("可複製的完整教學摘要", summary, height=300)

        st.download_button(
            "📥 下載文化情境教學設計",
            data=summary,
            file_name="華語文化情境教學設計.txt",
            mime="text/plain"
        )

st.divider()
st.caption("華語教學備課工作站｜第八項自創工具")
