
import streamlit as st
import random
import re

st.set_page_config(
    page_title="華語聲調練習設計器",
    page_icon="🎵",
    layout="wide"
)

st.title("🎵 華語聲調練習設計器")
st.write("協助華語教師整理生詞聲調、設計辨識練習與課堂活動。")

st.info(
    "使用方式：每行輸入一個生詞，格式為「中文,拼音」。"
    "拼音請使用聲調數字 1～5，例如：媽媽,ma1 ma1"
)

st.header("一、生詞與拼音輸入")

default_words = """媽媽,ma1 ma1
麻煩,ma2 fan2
馬上,ma3 shang4
罵人,ma4 ren2
水果,shui3 guo3
很好,hen3 hao3"""

word_text = st.text_area(
    "請輸入生詞（每行一筆）",
    value=default_words,
    height=180
)

def parse_words(text):
    results = []
    errors = []

    for line_no, line in enumerate(text.splitlines(), start=1):
        line = line.strip()

        if not line:
            continue

        if "," not in line and "，" not in line:
            errors.append(f"第 {line_no} 行缺少逗號，請使用「中文,拼音」格式。")
            continue

        parts = re.split(r"[,，]", line, maxsplit=1)
        word = parts[0].strip()
        pinyin = parts[1].strip()

        tones = re.findall(r"[a-zA-ZüÜvV]+([1-5])", pinyin)

        if not word or not pinyin:
            errors.append(f"第 {line_no} 行的中文或拼音是空的。")
            continue

        if not tones:
            errors.append(f"第 {line_no} 行找不到聲調數字，請檢查拼音。")
            continue

        results.append({
            "word": word,
            "pinyin": pinyin,
            "tones": tones
        })

    return results, errors


words, errors = parse_words(word_text)

if errors:
    for error in errors:
        st.warning(error)

st.caption(f"目前成功讀取 {len(words)} 筆生詞。")

st.divider()
st.header("二、聲調整理")

tone_names = {
    "1": "第一聲：高平調",
    "2": "第二聲：上升調",
    "3": "第三聲：先降後升（實際語流中常有變化）",
    "4": "第四聲：下降調",
    "5": "輕聲：輕短、依語境發音"
}

if words:
    for item in words:
        with st.container(border=True):
            st.subheader(item["word"])
            st.write(f"**拼音：** {item['pinyin']}")
            st.write(
                "**聲調：** " +
                "、".join(tone_names[t] for t in item["tones"])
            )
else:
    st.write("請先輸入有效的生詞資料。")

st.divider()
st.header("三、聲調統計")

if words:
    tone_count = {str(i): 0 for i in range(1, 6)}

    for item in words:
        for tone in item["tones"]:
            tone_count[tone] += 1

    cols = st.columns(5)

    for i, col in enumerate(cols, start=1):
        col.metric(
            f"第 {i} 聲" if i < 5 else "輕聲",
            tone_count[str(i)]
        )

st.divider()
st.header("四、聲調辨識練習")

if words:
    quiz_count = min(len(words), 10)

    if st.button("🎲 產生聲調練習題", type="primary"):
        quiz_words = random.sample(words, quiz_count)
        st.session_state.quiz = quiz_words
        st.session_state.answers = {}

    if "quiz" in st.session_state:
        st.write("請根據拼音，選擇各音節的聲調。")

        with st.form("tone_quiz"):
            answers = {}

            for i, item in enumerate(st.session_state.quiz):
                st.markdown(f"**第 {i + 1} 題：{item['word']}**")
                st.write(f"拼音：{item['pinyin']}")

                answers[i] = st.text_input(
                    "請輸入聲調數字（例如 123）",
                    key=f"answer_{i}",
                    placeholder="例如：33"
                )

            submitted = st.form_submit_button("檢查答案")

        if submitted:
            correct = 0

            st.subheader("練習結果")

            for i, item in enumerate(st.session_state.quiz):
                expected = "".join(item["tones"])
                actual = answers[i].strip()

                if actual == expected:
                    correct += 1
                    st.success(
                        f"{item['word']}：答對了！答案是 {expected}"
                    )
                else:
                    st.error(
                        f"{item['word']}：正確答案是 {expected}，"
                        f"你輸入的是 {actual or '未作答'}"
                    )

            st.metric("答對題數", f"{correct} / {len(st.session_state.quiz)}")

            if correct == len(st.session_state.quiz):
                st.balloons()
else:
    st.write("請先輸入至少一筆有效的生詞。")

st.divider()
st.header("五、教師教學建議")

st.write("""
1. **聽辨活動：** 教師讀出不同聲調的音節，學生辨認聲調。
2. **最小對比：** 選擇聲調不同但音節相近的詞語，讓學生比較。
3. **跟讀練習：** 教師示範後，學生進行個別或小組跟讀。
4. **情境應用：** 將生詞放入日常對話，練習在語境中正確使用。
5. **錯誤回饋：** 針對學生容易混淆的聲調，提供重複練習。
""")

st.caption(
    "教學提醒：本工具依照教師輸入的拼音聲調數字進行整理與測驗，"
    "不會自動辨識學生錄音，也不會判斷實際發音是否正確。"
)
