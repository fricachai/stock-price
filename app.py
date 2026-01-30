import pandas as pd

url = "https://www.twse.com.tw/exchangeReport/STOCK_DAY_AVG_ALL?response=open_data"

# 這個端點通常回 CSV（open_data），pandas 可以直接讀
df = pd.read_csv(url)

print(df.head())
df.to_csv("stock_day_avg_all.csv", index=False, encoding="utf-8-sig")