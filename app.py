import streamlit as st
import pandas as pd

st.title("資金繰りシミュレーション（テスト）")

# GASのロジックにある「初期キャッシュ」や「固定費」を再現
initial_cash = st.number_input("期首現金", value=1000000)
monthly_sga = st.number_input("月間販管費", value=200000)

st.write(f"現在の設定：毎月 {monthly_sga} 円が減っていきます。")

# 簡単な推移表を表示
data = {"月": [1, 2, 3, 4, 5, 6], 
        "残高": [initial_cash - (monthly_sga * i) for i in range(1, 7)]}
df = pd.DataFrame(data)
st.line_chart(df.set_index("月"))
st.table(df)