import streamlit as st

st.title("📊 Streamlit + Pandas + Plotly")

st.write("歡迎來到資料分析與視覺化網站！")

st.divider()

st.header("Streamlit、Pandas 與 Plotly 的結合")

st.subheader("Streamlit")

st.write(
    """
    Streamlit 是一個 Python Web App 框架，
    可以讓我們只使用 Python 就快速建立互動式網頁。
    """
)

st.subheader("Pandas")

st.write(
    """
    Pandas 是 Python 常用的資料分析套件，
    可以使用 DataFrame 進行資料讀取、整理、
    篩選與分析。
    """
)

st.subheader("Plotly")

st.write(
    """
    Plotly 是一個互動式資料視覺化套件，
    可以製作散佈圖、折線圖、長條圖等各種互動式圖表。
    """
)

st.subheader("三者如何合作？")

st.write(
    """
    在這個專案中：

    - Pandas：負責資料處理
    - Plotly：負責資料視覺化
    - Streamlit：負責建立 Web App 與使用者介面

    將三者結合後，就可以快速建立一個
    具有資料展示與互動式圖表的資料分析網站。
    """
)

st.divider()

st.info("請從左側選單選擇其他頁面。")