
import streamlit as st
import re

st.set_page_config(
    page_title="漢字拆解與識字教學器",
    page_icon="🈶",
    layout="wide"
)

st.title("🈶 漢字拆解與識字教學器")
st.caption("協助華語教師整理漢字資訊，設計識字活動與課堂練習。")

st.info("本工具提供教學設計輔助。漢字部件、筆畫及字形分析請由教師確認，不會自動保證所有字源或拆解結果正確。")

st.subheader("一、輸入漢字資料")

col1, col2 = st.columns(2)

with col1:
    characters = st.text_input(
        "教學漢字或詞語",
        placeholder="例如：台灣、水果、好吃"
    )
    level = st.selectbox(
        "學生程度",
        ["初級", "中級", "高級"]
    )
    structure = st.selectbox(
        "字形結構",
        ["請選擇", "獨體字", "左右結構", "上下結構", "左中右結構", "上中下結構", "半包圍結構", "全包圍結構", "其他／待確認"]
    )

with col2:
    radical = st.text_input(
        "部首（可自行填寫）",
        placeholder="例如：口、木、氵"
    )
    components = st.text_input(
        "部件拆解（可自行填寫）",
        placeholder="例如：好＝女＋子"
    )
    strokes = st.text_input(
        "筆畫數（可自行填寫）",
        placeholder="例如：6"
    )

examples = st.text_area(
    "相關例詞",
    placeholder="例如：水果、蘋果、香蕉、好吃",
    height=90
)

learning_goal = st.text_area(
    "教學目標",
    placeholder="例如：學生能辨認目標漢字，理解字形組成，並運用相關詞語造句。",
    height=90
)

st.subheader("二、選擇識字教學活動")

activity = st.multiselect(
    "想使用的活動類型",
    [
        "部件拼圖",
        "字形觀察",
        "漢字配對",
        "詞語分類",
        "看圖識字",
        "造詞造句",
        "小組競賽",
        "書寫練習"
    ],
    default=["字形觀察", "漢字配對", "造詞造句"]
)

duration = st.selectbox(
    "預計活動時間",
    ["5分鐘", "10分鐘", "15分鐘", "20分鐘", "30分鐘"]
)

extra = st.text_area(
    "其他教學需求（選填）",
    placeholder="例如：希望活動適合外籍初級學習者，並且可以兩人一組完成。"
)

if st.button("✨ 生成識字教學設計", type="primary"):
    if not characters.strip():
        st.warning("請先輸入至少一個漢字或詞語！")
    else:
        char_list = [
            item for item in re.split(r"[\s,，、]+", characters.strip())
            if item
        ]

        st.success("教學設計已生成！")

        st.subheader("三、漢字教學資料整理")

        for item in char_list:
            st.markdown(f"### 🔤 {item}")
            st.write(f"- 學習程度：{level}")
            st.write(f"- 字形結構：{structure}")
            st.write(f"- 部首：{radical if radical else '教師待補充'}")
            st.write(f"- 部件拆解：{components if components else '教師待補充'}")
            st.write(f"- 筆畫數：{strokes if strokes else '教師待補充'}")

        st.subheader("四、識字教學活動")

        st.write(f"**教學目標：** {learning_goal if learning_goal else '教師可依課程需求補充。'}")
        st.write(f"**活動時間：** {duration}")

        if activity:
            for i, act in enumerate(activity, 1):
                st.markdown(f"**活動 {i}：{act}**")

                if act == "部件拼圖":
                    st.write("教師將漢字部件分開呈現，請學生重新組合成正確的漢字。")
                elif act == "字形觀察":
                    st.write("引導學生觀察漢字的部件、位置與字形結構。")
                elif act == "漢字配對":
                    st.write("學生將漢字與圖片、拼音或意思進行配對。")
                elif act == "詞語分類":
                    st.write("請學生依照詞義或共同特徵，將詞語分組。")
                elif act == "看圖識字":
                    st.write("教師展示圖片，請學生辨認對應的漢字或詞語。")
                elif act == "造詞造句":
                    st.write("請學生運用目標漢字組詞，再用詞語完成句子。")
                elif act == "小組競賽":
                    st.write("學生分組進行認字、配對或造詞競賽。")
                elif act == "書寫練習":
                    st.write("學生觀察筆順示範後，練習書寫目標漢字。")

        st.subheader("五、相關例詞")
        st.write(examples if examples else "尚未輸入例詞。")

        st.subheader("六、教師教學提醒")
        st.write("1. 先確認漢字的正確部首、筆畫及部件分析。")
        st.write("2. 依學生程度調整漢字數量與活動難度。")
        st.write("3. 可搭配圖片、實物或生活情境協助學生理解。")
        st.write("4. 鼓勵學生將新學漢字運用在日常溝通中。")

        st.subheader("七、教學設計摘要")
        summary = f"""
漢字拆解與識字教學設計

目標漢字／詞語：{characters}
學生程度：{level}
字形結構：{structure}
部首：{radical}
部件拆解：{components}
筆畫數：{strokes}
相關例詞：{examples}
教學目標：{learning_goal}
活動類型：{', '.join(activity)}
活動時間：{duration}
其他需求：{extra}
"""
        st.text_area("可複製的教學摘要", summary, height=250)
        st.download_button(
            "📥 下載教學設計文字檔",
            data=summary,
            file_name="漢字識字教學設計.txt",
            mime="text/plain"
        )

st.divider()
st.caption("華語教學備課工作站｜第七項自創工具")
