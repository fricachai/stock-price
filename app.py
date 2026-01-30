import streamlit as st
import pandas as pd
import requests

st.title("TWSE OpenAPI：上市個股日收盤價及月平均價")

URL = "https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_AVG_ALL"

@st.cache_data(show_spinner=True)
def load_openapi():
    r = requests.get(URL, timeout=30, headers={"User-Agent": "Mozilla/5.0"})
    r.raise_for_status()
    data = r.json()                 # 這裡是 list[dict]
    return pd.DataFrame(data)

try:
    df = load_openapi()
    st.success(f"成功載入：{len(df)} 筆")
    st.dataframe(df.head(50), use_container_width=True)

    st.download_button(
        "下載 CSV",
        data=df.to_csv(index=False, encoding="utf-8-sig"),
        file_name="stock_day_avg_all.csv",
        mime="text/csv",
    )
except Exception as e:
    st.error("載入失敗")
    st.exception(e)
