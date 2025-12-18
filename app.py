import streamlit as st
import pandas as pd

st.title("📅 월별 예산 관리 대시보드")

# 예산 입력
budget = st.number_input("이번 달 예산 (원)", min_value=0, step=10000)

# 소비 데이터 불러오기
try:
    df = pd.read_csv("spending.csv")
except:
    st.warning("소비 데이터가 없습니다.")
    st.stop()

total_spent = df["amount"].sum()

st.metric("총 소비 금액", f"{total_spent:,} 원")

if budget > 0:
    usage_rate = (total_spent / budget) * 100
    st.progress(min(int(usage_rate), 100))
    st.write(f"예산 사용률: **{usage_rate:.1f}%**")

    if usage_rate > 100:
        st.error("🚨 예산을 초과했습니다! 소비를 줄여보세요.")
    elif usage_rate > 80:
        st.warning("⚠️ 예산의 80% 이상 사용 중입니다.")
    else:
        st.success("👍 예산을 잘 관리하고 있어요!")

else:
    st.info("예산을 입력해 주세요.")
