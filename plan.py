import streamlit as st
from pathlib import Path
from lxml import etree as E
import zipfile,io,re
ROOT=Path(__file__).parent

st.header('운영계획서 생성')
st.caption('2026 원본 서식 기반 · 문서 생성 시범판 v0.3')
kind=st.radio('문서 선택',['기초학력 보장 운영계획','학력신장 운영계획'])
year=st.number_input('학년도',2026,2035,2026); school=st.text_input('학교명','○○초등학교')
st.info('2026 지침 및 원본을 바탕으로 한 초안입니다. 학년도 변경 시 해당 연도 공문 근거를 직접 확인하세요. 학생 개인정보는 입력하지 마세요.')
principal=st.text_input('교장'); vice=st.text_input('교감'); manager=st.text_input('학습지원담당교원')
classes=st.number_input('학급 수',0,200,16); students=st.number_input('학생 수',0,10000,297)
rows=st.data_editor([{'학년':g,'진단 참여':n,'미도달':m} for g,n,m in zip(range(2,7),[52,36,65,49,51],[5,3,10,6,8])],disabled=['학년'],key='diagnosis')
counts=[int(r['진단 참여']) for r in rows]; misses=[int(r['미도달']) for r in rows]
rate=st.number_input('교과보충 차시당 단가',0,100000,33000); n=st.number_input('지도교사 수 (시범판 최대 7명)',1,7,7)
months=st.data_editor([{'월':m,'차시':v} for m,v in zip(range(5,11),[8,8,8,4,8,4])],disabled=['월'],key='months'); hours=sum(int(r['차시']) for r in months)
contract=st.number_input('교사별 예산 편성 차시',0,500,40); budget=rate*n*contract
st.metric('교과보충 예산',f'{budget:,}원'); st.write(f'월별 계획 합계: {hours}차시 / 예산 기준: {contract}차시')
valid=hours==contract and all(0<=m<=c for c,m in zip(counts,misses))
if not valid: st.error('월별 차시와 예산 또는 진단 인원을 확인하세요. 불일치 상태에서는 생성할 수 없습니다.')
if kind=='학력신장 운영계획': st.warning('학력신장 문서는 학교명과 제목만 변경하는 원본 기반 초안입니다. 예산은 한글에서 직접 검토하세요.')
else: st.caption('교과보충 이외 사업의 예산과 운영계획은 원본 예시를 유지합니다. 학교별 수정이 필요합니다.')
refs=st.text_area('교육청 및 교육지원청 시행 근거 (확인한 공문명·날짜)', '2026. 전북특별자치도교육청 기초학력 보장 시행 계획 (공문 날짜 확인 필요)\n2026. 전북특별자치도순창교육지원청 기초학력 보장 운영 계획(2026.3.19.)')
def generate():
 path=ROOT/'templates'/('plan.hwpx' if kind.startswith('기초') else 'achievement.hwpx'); result=io.BytesIO()
 with zipfile.ZipFile(path) as z,zipfile.ZipFile(result,'w') as w:
  for info in z.infolist():
   b=z.read(info.filename); match=re.fullmatch(r'Contents/section(\d+).xml',info.filename)
   if match:
    s=int(match[1]); root=E.fromstring(b); ts=root.xpath('//*[local-name()="t"]')
    def put(i,v): ts[i].text=str(v)
    for t in ts:
     if t.text: t.text=t.text.replace('○○초등학교',school).replace('○○초',school.removesuffix('등학교'))
    for t in ts:
     if t.text: t.text=t.text.replace('2026',str(year))
    if kind.startswith('기초') and s==0:
     for i,v in {33:school,34:principal,35:vice,36:manager,46:classes,47:students,48:sum(misses),112:sum(counts),146:sum(misses),154:f'{100*sum(misses)/max(1,sum(counts)):.1f}%'}.items(): put(i,v)
     for j,(c,m) in enumerate(zip(counts,misses)): put(107+j,c);put(141+j,m);put(149+j,f'{100*m/max(1,c):.1f}%')
     lines=refs.splitlines();
     if len(lines)>=2:
      for i,v in zip([13,14],lines):
       put(i,'  ❍ '+v)
       for child in list(ts[i]): ts[i].remove(child)
    if kind.startswith('기초') and s==2:
     put(356,f'{year}.4.20.~12.31. 매주 월,수 14:30~15:10')
     for j in range(7):
      for k,r in enumerate(months): put(120+33*j+4*k,r['차시'] if j<n else '')
     for i in [395,396,512,515]: put(i,f'{budget:,}'+('원' if i==512 else ''))
     put(503,f'  - 소요예산: 총{budget:,}원');put(511,f'{rate:,}원×{contract}차시×{n}명=');put(367,f' : 총{25492500+budget:,}원')
    b=E.tostring(root,encoding='UTF-8',xml_declaration=True)
   w.writestr(info,b)
 return result.getvalue()
if st.button('한글 문서 생성',disabled=not valid and kind.startswith('기초')):
 st.download_button('HWPX 내려받기',generate(),file_name=f'{year}_{kind}_초안.hwpx',mime='application/zip')
