import pandas as pd
import matplotlib.pyplot as plt

# CSVを読み込む
df = pd.read_csv("expenses.csv")

# 日付をdatetime型に変換
df["date"] = pd.to_datetime(df["date"])

# 月情報を追加
df["month"] = df["date"].dt.to_period("M")

# 最新月を取得
latest_month = df["month"].max()
monthly_df = df[df["month"] == latest_month]

# カテゴリ別に合計し、金額順に並べ替え
category_sum = (
    monthly_df.groupby("category")["amount"]
    .sum()
    .sort_values(ascending=False)
)

# 上位5カテゴリ + その他
top5 = category_sum.head(5)
others = category_sum.iloc[5:].sum()

if others > 0:
    top5["その他"] = others

# 棒グラフで可視化
plt.figure()
top5.plot(kind="bar")
plt.title(f"{latest_month} カテゴリ別支出")
plt.xlabel("カテゴリ")
plt.ylabel("金額（円）")
plt.tight_layout()
plt.show()
