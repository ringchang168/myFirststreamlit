import streamlit as st
import plotly.express as px

st.title("📊 點圖頁")

st.write("根據 Plotly 內建的 Iris 資料製作點圖。")

st.divider()

# 取得 Iris DataFrame
df = px.data.iris()

# 建立 Scatter Plot
fig = px.scatter(
    df,
    x="sepal_length",
    y="sepal_width",
    color="species",
    title="Iris 花萼長度與花萼寬度關係圖",
    labels={
        "sepal_length": "花萼長度",
        "sepal_width": "花萼寬度",
        "species": "種類"
    },
    hover_data=[
        "petal_length",
        "petal_width",
        "species"
    ]
)

# 顯示 Plotly 圖表
st.plotly_chart(
    fig,
    use_container_width=True
)