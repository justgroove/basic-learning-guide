# 공개 시범판 v0.3
1. GitHub 새 저장소에 이 폴더의 파일을 올립니다(비밀키 제외).
2. https://share.streamlit.io 에서 GitHub 연결 → Create app → app.py 선택 → Deploy.
3. Advanced settings / Secrets에 아래 값을 설정합니다. 공개 주소를 스마트폰에서 테스트합니다.
```
OPENAI_API_KEY = "실제 키"
OPENAI_MODEL = "gpt-4.1-mini"
SUPABASE_URL = "프로젝트 URL"
SUPABASE_KEY = "서버 전용 service_role 키"
ADMIN_PASSWORD = "긴 임의 비밀번호"
```
Supabase SQL Editor에서 schema.sql 실행. 문의는 공개 열람되므로 개인정보 입력 금지. 실제 운영 전 인증·접근통제·요청 제한 강화 필요. AI는 현재 선별 요약 자료만 사용하며 전체 길라잡이 색인 미구축. HWPX는 원본 기반 초안으로 다른 사업 예산은 예시 유지, 교사 표는 최대 7개 고정. 한글에서 열어 검토 필요. 공개 배포 및 API 연결은 아직 하지 않음.
로컬 실행: py -3.13 -m pip install -r requirements.txt / py -3.13 -m streamlit run app.py
