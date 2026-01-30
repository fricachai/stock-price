import streamlit as st
import pandas as pd
import requests
import io

st.title("TWSE 個股日收盤價（修正中文亂碼）")

URL = "https://www.twse.com.tw/exchangeReport/STOCK_DAY_AVG_ALL?response=open_data"

@st.cache_data
def load_twse_fixed():
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(URL, headers=headers, timeout=30, verify=False)
    r.raise_for_status()

    # 關鍵：用 cp950（Big5）
    df = pd.read_csv(
        io.StringIO(r.text),
        encoding="cp950"
    )
    return df

df = load_twse_fixed()

st.dataframe(df.head(20))

st.download_button(
    "下載 CSV（Excel 正常中文）",
    data=df.to_csv(index=False, encoding="utf-8-sig"),
    file_name="stock_day_avg_all_utf8.csv",
    mime="text/csv",
)
