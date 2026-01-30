import streamlit as st
import pandas as pd
import requests
import io

st.title("TWSE 個股日收盤價（盤後）")

url = "https://www.twse.com.tw/exchangeReport/STOCK_DAY_AVG_ALL?response=open_data"

@st.cache_data(show_spinner=True)
def load_twse_data():
    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept": "text/csv,application/json",
    }

    resp = requests.get(url, headers=headers, timeout=30)
    resp.raise_for_status()  # 若被擋，這裡會直接報錯

    # TWSE open_data 通常是 UTF-8 CSV
    data = resp.text

    df = pd.read_csv(io.StringIO(data))
    return df

try:
    df = load_twse_data()
    st.success(f"成功載入資料，共 {len(df)} 筆")

    st.dataframe(df.head(20))

    st.download_button(
        "下載 CSV",
        data=df.to_csv(index=False, encoding="utf-8-sig"),
        file_name="stock_day_avg_all.csv",
        mime="text/csv"
    )

except Exception as e:
    st.error("資料載入失敗")
    st.exception(e)
