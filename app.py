import streamlit as st

st.set_page_config(
    page_title="Streamlit + Pandas + Plotly",
    page_icon="📊",
    layout="wide"
)

pages = [
    st.Page(
        "page/首頁.py",
        title="首頁",
        icon="🏠"
    ),
    st.Page(
        "page/資料說明頁.py",
        title="資料說明頁",
        icon="📋"
    ),
    st.Page(
        "page/點圖頁.py",
        title="點圖頁",
        icon="📊"
    ),
    st.Page(
        "page/nba.py",
        title="NBA 得分籃板圖",
        icon="🏀"
    )
]

pg = st.navigation(pages)

pg.run()