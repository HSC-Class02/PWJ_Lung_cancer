# 국내 흡연율과 폐암 발생 추이 통계 분석

## 📊 대시보드 바로가기
[![대시보드 바로가기](https://img.shields.io/badge/📊%20통계%20대시보드-바로가기-blue?style=for-the-badge)](https://hsc-class02.github.io/PWJ_Lung_cancer/)

**대시보드 URL:** https://hsc-class02.github.io/PWJ_Lung_cancer/

## 탐구 주제
**국내 흡연자 비율과 폐암 발병률(발생 추이)의 통계적 비교**, 그리고 담배 속 발암물질이 폐세포 DNA를 손상시키는 생물학적 기전.

## 탐구 목적
- 한국의 연도별 성인 흡연율(전체·남성·여성) 변화 확인
- 국내 폐암 신규 발생자 수 및, 자료 확보 시 인구 10만 명당 발생률(특히 연령표준화 발생률) 추이 분석
- 흡연율과 폐암 발생 추이를 그래프로 비교하고, 관계 및 한계 해석
- 발암물질의 DNA 손상과 돌연변이 축적 기전을 통계 탐구와 연결

## 데이터와 분석
- 흡연율: `data/smoking_rates.csv`
- 폐암 신규 발생자: `data/lung_cancer_cases.csv`
- 분석 코드: `scripts/analyze.py`
- 분석은 각 지표의 추이와 공통 기간(현재 자료상 2021–2023)의 지수화 비교 그래프를 생성합니다. 지수화는 공통 시작연도 값을 100으로 환산해 상대적 변화만 비교합니다.

## 실행
```bash
pip install -r requirements.txt
python scripts/analyze.py
```
그래프는 `outputs/` 폴더에 생성됩니다.

## 해석상 주의
현재 CSV는 탐구용 요약값이며, 공식 원자료와 정의·연도·수치 검증이 필요합니다. 흡연율(%)과 폐암 신규 환자 수(명)는 서로 다른 지표입니다. 같은 연도의 값만 비교하거나 상관계수를 계산해 흡연이 폐암을 유발한다는 인과관계를 입증할 수 없습니다. 폐암은 발병까지 긴 시간이 걸릴 수 있고, 과거 흡연, 인구 고령화, 성별, 간접흡연, 대기오염, 직업적 노출 등 여러 요인이 영향을 줍니다. 가능하다면 폐암 발생자 수 대신 인구 10만 명당 발생률 및 연령표준화 발생률, 더 긴 기간의 흡연율 자료를 확보해 분석하세요.

## 참고 자료(원자료 확인 필요)
- 국가 지표 흡연율: https://www.index.go.kr/unity/potal/eNara/sub/showStblGams3.do?stts_cd=423701
- 국가암정보센터: https://www.cancer.go.kr/lay1/S1T639C641/contents.do
- KOSIS: https://kosis.kr
