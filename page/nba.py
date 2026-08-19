import streamlit as st
import mysql.connector
import pandas as pd
import plotly.express as px

st.title("🏀 NBA 得分籃板關係圖")

st.write("使用 NBA 資料庫中的球員資料製作得分與籃板關係圖。")

st.divider()

# 取得 secrets.toml 的 MySQL 設定
mysql_config = st.secrets["mysql"]

# 連接 MySQL
conn = mysql.connector.connect(
    host=mysql_config["host"],
    port=mysql_config["port"],
    user=mysql_config["user"],
    password=mysql_config["password"],
    database=mysql_config["database"]
)

query = """
SELECT
    career_summaries.personId,
    career_summaries.ppg,
    career_summaries.rpg,
    players.pos,
    players.heightMeters
FROM career_summaries
JOIN players
    ON career_summaries.personId = players.personId
"""

df = pd.read_sql(query, conn)

conn.close()

# 移除缺失資料
df = df.dropna(
    subset=[
        "ppg",
        "rpg",
        "pos",
        "heightMeters"
    ]
)

# 身高分成 6 個等級
df["height_level"] = pd.cut(
    df["heightMeters"],
    bins=6,
    labels=[1, 2, 3, 4, 5, 6],
    include_lowest=True
)

# 建立 Scatter
fig = px.scatter(
    df,
    x="ppg",
    y="rpg",
    color="pos",
    size="height_level",
    title="得分籃板關係圖",
    labels={
        "ppg": "平均每場得分",
        "rpg": "平均每場籃板",
        "pos": "位置",
        "height_level": "身高等級"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
)