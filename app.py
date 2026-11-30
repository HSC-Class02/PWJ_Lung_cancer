import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).parent
st.set_page_config(page_title="흡연율 & 폐암 통계", page_icon="🫁", layout="wide")
st.title("🇰🇷 국내 흡연율과 폐암 발생 통계")
st.caption("국내 연도별 흡연율과 폐암 발생 추이를 탐구하는 데이터 대시보드")

smoke_path = ROOT / "data" / "smoking_rates.csv"
cancer_path = ROOT / "data" / "lung_cancer_cases.csv"
smoking = pd.read_csv(smoke_path)
cancer = pd.read_csv(cancer_path)

st.sidebar.header("분석 설정")
years = sorted(set(smoking.year).intersection(set(cancer.year)))
if years:
    selected_year = st.sidebar.selectbox("두 자료가 공통으로 존재하는 연도", years)
else:
    selected_year = None

c1, c2 = st.columns(2)
with c1:
    st.subheader("흡연율")
    latest = smoking.sort_values("year").iloc[-1]
    st.metric(f"{int(latest.year)}년 전체 흡연율", f'{latest.total_percent:.1f}%')
    st.caption("남성 및 여성 흡연율 포함 (CSV 기준)")
with c2:
    st.subheader("폐암 신규 발생자")
    last = cancer.sort_values("year").iloc[-1]
    st.metric(f"{int(last.year)}년 신규 발생", f'{int(last.new_cases):,}명')
    st.caption("CSV에 수록된 신규 발생자 수 (발생률과 구분)")

st.divider()
st.subheader("연도별 흡연율")
fig, ax = plt.subplots(figsize=(9, 4))
for col, label in [("total_percent", "전체"), ("male_percent", "남성"), ("female_percent", "여성")]:
    ax.plot(smoking.year, smoking[col], marker="o", label=label)
ax.set_ylabel("흡연율 (%)")
ax.set_xlabel("연도")
ax.legend()
ax.grid(alpha=0.3)
st.pyplot(fig, use_container_width=True)
plt.close(fig)

st.subheader("연도별 폐암 신규 발생자 수")
fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(cancer.year, cancer.new_cases, marker="o")
ax.set_ylabel("신규 발생자 수 (명)")
ax.set_xlabel("연도")
ax.grid(alpha=0.3)
st.pyplot(fig, use_container_width=True)
plt.close(fig)

st.subheader("흡연율과 폐암 신규 발생 추이 비교")
merged = smoking.merge(cancer, on="year").sort_values("year")
if len(merged):
    base = merged.iloc[0]
    merged["흡연율 지수"] = merged.total_percent / base.total_percent * 100
    merged["폐암 신규 발생 지수"] = merged.new_cases / base.new_cases * 100
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(merged.year, merged["흡연율 지수"], marker="o", label="흡연율 지수")
    ax.plot(merged.year, merged["폐암 신규 발생 지수"], marker="o", label="폐암 신규 발생 지수")
    ax.axhline(100, linestyle="--")
    ax.set_ylabel("지수 (공통 첫 연도=100)")
    ax.set_xlabel("연도")
    ax.legend()
    ax.grid(alpha=0.3)
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)
    st.dataframe(merged, use_container_width=True)
else:
    st.info("두 데이터에 공통 연도가 없어 비교 그래프를 만들 수 없습니다.")

st.warning("주의: 이 저장소의 데이터는 탐구용 요약값이며 공식 원자료와 수치·정의·연도 범위를 대조 검증해야 합니다. 흡연율과 폐암 발생 추이의 동시 변화는 인과관계를 증명하지 않습니다. 폐암 발생자 수(건수)와 발생률은 다른 지표입니다.")
st.markdown("**자료 출처 확인:** 국가 통계 원문을 확인한 뒤 출처 링크와 산출 기준을 보고서에 기재하세요.")
