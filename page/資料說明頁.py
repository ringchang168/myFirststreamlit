import streamlit as st
import plotly.express as px

st.title("📋 資料說明頁")

st.write("以下是 Plotly 內建的 Iris 資料集。")

st.divider()

# 取得 Plotly 內建 Iris DataFrame
df = px.data.iris()

st.header("Iris DataFrame")

# 顯示完整資料
st.dataframe(
    df,
    use_container_width=True
)

st.divider()

st.header("資料集資訊")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        label="資料筆數",
        value=df.shape[0]
    )

with col2:
    st.metric(
        label="欄位數量",
        value=df.shape[1]
    )

st.subheader("欄位說明")

st.write(
    """
    Iris 資料集包含：

    - **sepal_length**：花萼長度
    - **sepal_width**：花萼寬度
    - **petal_length**：花瓣長度
    - **petal_width**：花瓣寬度
    - **species**：鳶尾花種類
    - **species_id**：鳶尾花種類編號
    """
)