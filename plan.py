import streamlit as st
st.header('운영계획서 미리보기')
st.caption('가상 예시 · 단가는 시연용 기본값이며 실제 사업 지침 확인 필요 · 2026 학교 운영계획 기반 · 복사하여 한글에서 편집할 수 있는 초안')
year=st.number_input('학년도',2026,2035,2026)
school=st.text_input('학교명','가상초등학교')
kind=st.radio('문서 선택',['기초학력 보장 운영계획','학력신장 운영계획'])
classes=st.number_input('학급 수',1,200,16); students=st.number_input('학생 수',1,10000,297)
rows=st.data_editor([{'학년':g,'진단 참여':n,'미도달':m} for g,n,m in zip(range(2,7),[52,36,65,49,51],[5,3,10,6,8])],disabled=['학년'],key='diag_preview')
programs=st.multiselect('운영 사업',['미래학교','기초학력 선도학교','두드림학교','교과보충','학습지원튜터','중위권 교과보충','학습도약 계절학기','우리마을선생님'],default=['미래학교','기초학력 선도학교','두드림학교','교과보충','학습지원튜터'])
refs=st.text_area('시행 근거','기초학력 보장법 및 시행령\n해당 학년도 교육청 및 교육지원청 시행 계획(공문 확인 후 기재)')
context=st.text_area('학교 실태 및 지원 필요성','학생 간 학력격차 및 개별 학습지원 필요성을 고려하여 맞춤형 지원을 운영함.')
contents={'미래학교':'국어·수학 중심의 맞춤형 보충지도 및 학습 피드백','기초학력 선도학교':'담임교사와 협력강사가 정규수업에서 협력수업을 실시하고 소집단 및 개별 지도를 병행함.','두드림학교':'정서행동 지원, 진로동기 강화, 소그룹 맞춤형 지도 및 사례관리 협의회 운영','교과보충':'진단 결과에 따른 읽기·쓰기·셈하기 및 교과별 학습결손 보완','학습지원튜터':'학생별 학습 수준에 따른 개별 지도 및 향상도 점검','중위권 교과보충':'교과별 취약 영역 보충 및 자기주도 학습 지원','학습도약 계절학기':'방학 중 집중 보충지도','우리마을선생님':'지역 인력과 연계한 맞춤형 학습지원'}
parts=[]; budgets=[]; valid=True
for p in programs:
 with st.expander(p+' 세부 운영계획',expanded=p=='교과보충'):
  target=st.text_input('대상', '학습지원대상학생',key=p+'target'); period=st.text_input('운영 기간','5~12월',key=p+'period'); content=st.text_area('지도 내용',contents[p],key=p+'content')
  internal_default=7 if p=='교과보충' else (1 if p=='중위권 교과보충' else 0)
  external_default=1 if p in ['미래학교','기초학력 선도학교','학습지원튜터'] else 0
  st.markdown('**내부강사 · 차시당 33,000원**')
  ni=st.number_input('내부강사 인원(명)',0,100,internal_default,key=p+'ni')
  hi=st.number_input('내부강사 1인당 차시',0,1000,40 if internal_default else 0,key=p+'hi')
  st.markdown('**외부강사 · 차시당 35,000원**')
  ne=st.number_input('외부강사 인원(명)',0,100,external_default,key=p+'ne')
  he=st.number_input('외부강사 1인당 차시',0,1000,{'미래학교':80,'기초학력 선도학교':350,'학습지원튜터':120}.get(p,0),key=p+'he')
  extra=st.number_input('기타 운영비(원)',0,100000000,0,key=p+'extra')
  ai=ni*hi*33000; ae=ne*he*35000; amount=ai+ae+extra
  st.write(f'내부강사비 {ai:,}원 / 외부강사비 {ae:,}원 / 사업 합계 {amount:,}원')
  parts.append(f'### {len(parts)+1}. {p}\n- 대상: {target}\n- 기간: {period}\n- 운영 내용: {content}\n- 내부강사: {ni}명 / 1인당 {hi}차시\n- 외부강사: {ne}명 / 1인당 {he}차시')
  for label,n,h,rate in [('내부강사',ni,hi,33000),('외부강사',ne,he,35000)]:
   if n:
    budgets.append((p+' '+label,f'{rate:,}원 × {h}차시 × {n}명',n*h*rate))
    if p in ['교과보충','중위권 교과보충']:
     base,rem=divmod(h,6)
     monthly=st.data_editor([{'월':m,'차시':base+(i<rem)} for i,m in enumerate(range(5,11))],disabled=['월'],key=p+label+'monthly'+str(h)); total=sum(int(r['차시'] or 0) for r in monthly); valid=valid and total==h and all(int(r['차시'] or 0)>=0 for r in monthly); st.write(f'{label} 월별 합계 {total}차시 / 예산 기준 {h}차시'); parts.append(label+' 월별 지도계획: '+', '.join(f"{r['월']}월 {r['차시']}차시" for r in monthly))
  if extra or not (ni or ne): budgets.append((p+' 운영비',f'{extra:,}원',extra))

try:
 counts=[int(r['진단 참여']) for r in rows]; misses=[int(r['미도달']) for r in rows]; valid=valid and all(0<=m<=c for c,m in zip(counts,misses)) and sum(counts)<=students
except (TypeError,ValueError): valid=False; counts=[]; misses=[]
if not valid: st.error('진단 인원 또는 월별 차시와 예산 기준을 확인하세요.')
if st.button('운영계획서 미리보기 생성',disabled=not valid,use_container_width=True):
 lines=[f'# {year}학년도 {kind}',school,'## Ⅰ. 근거 및 목적',refs,'- 단위학교 기초학력 책임지도 실현\n- 학생별 맞춤형 지원을 통한 기초역량 형성','## Ⅱ. 학교 현황',f'학급 수 {classes} / 학생 수 {students} / 미도달 {sum(misses)}명',context,'| 학년 | 진단 참여 | 미도달 | 비율 |\n|---|---:|---:|---:|']
 lines[-1]+='\n'+'\n'.join(f'| {g}학년 | {c} | {m} | {100*m/max(c,1):.1f}% |' for g,c,m in zip(range(2,7),counts,misses))+f'\n| 계 | {sum(counts)} | {sum(misses)} | {100*sum(misses)/max(sum(counts),1):.1f}% |'
 lines+=['## Ⅲ. 학습지원대상학생 선정 및 지원','- 3월 진단 → 학기 초 지원협의회 심의 및 선정 → 보호자 안내 및 맞춤형 지원 → 연중 향상도 점검 및 이력 관리\n- 학교장 총괄, 교감 기획·관리, 담당교원 학생지도, 상담·보건·복지 및 행정 지원 연계','## Ⅳ. 학생 맞춤형 지원 계획','학생별 진단 결과, 보호자 동의, 지원 프로그램 및 향상도는 학교 내부 관리표에 별도 기록함.','## Ⅴ. 사업별 운영 계획']+parts+['## Ⅵ. 예산 사용계획',f'총 소요예산: {sum(b[2] for b in budgets):,}원','| 사업 | 산출식 | 금액 |\n|---|---|---:|\n'+'\n'.join(f'| {p} | {f} | {a:,}원 |' for p,f,a in budgets),'## Ⅶ. 기대효과','- 기초학력 책임지도 강화 및 학습결손 예방\n- 학생의 자기주도적 학습 역량 신장','붙임: 학습성장 이력관리 카드, 연간 운영계획서, 지도일지(공식 서식 메뉴 참고)']
 st.session_state.preview='\n\n'.join(lines)
if st.session_state.get('preview'):
 st.divider(); st.subheader('생성된 문서'); st.markdown(st.session_state.preview); st.caption('아래 코드 영역의 복사 아이콘으로 전체 내용을 복사할 수 있습니다. 입력을 변경한 경우 다시 생성하세요.'); st.code(st.session_state.preview,language=None); st.download_button('텍스트로 저장',st.session_state.preview,file_name='운영계획_초안.txt',mime='text/plain')
