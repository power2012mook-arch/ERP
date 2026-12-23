# -*- coding: utf-8 -*-
"""관리자 7부 : 제안관리 (특허 제안 시스템) — 제안서 생성(AI) · HTML 발송 · 수신 추적 · 홍보 · 템플릿 · 포트폴리오 · 회사정보 · 통계"""
from gen_common import *

THUMB = '<span class="thumb"></span>'

def ai_btn(txt='AI 초안'):
    return btn('<i class="ti ti-wand"></i> ' + txt, 'btn-navy mini')

# ---------------- 제안서 목록 ----------------
pst = {'임시저장': 'gray', '발송대기': 'orange', '발송완료': 'blue', '취소': 'red'}
rows = []
for d in [
    ('PR2026-0031', '임시저장', '', '', '니즈앤', '니즈앤 3종 사이트 제안', '18,700,000', '유양희', 0, 0, 0),
    ('PR2026-0030', '발송대기', '', '', '서울치과네트워크', '병원 홈페이지 리뉴얼 제안', '6,600,000', '김기태', 0, 0, 0),
    ('PR2026-0029', '발송완료', '12-10 09:12', '12-10 14:40', '대한금속', '제조업 홈페이지 제작 제안', '5,500,000', '유양희', 7, 2, 1),
    ('PR2026-0028', '발송완료', '12-05 16:30', '', '(주)한결물류', '물류 홈페이지 리뉴얼 제안', '4,400,000', '김기태', 0, 0, 0),
    ('PR2026-0027', '발송완료', '11-28 10:00', '11-29 09:05', '그린에너지텍', '태양광 홈페이지 제작 제안', '7,700,000', '김기태', 3, 0, 0),
]:
    rcv = badge('수신완료', 'green') + f'<span class="sub">{d[3]}</span>' if d[3] else badge('수신전', 'gray')
    rows.append([badge(d[1], pst[d[1]]), d[0], d[2] or '-', rcv, (f'<a href="proposal_doc_form.html" class="tit">{d[4]}</a><span class="sub">{d[5]}</span>', 'class="l"'), (d[6], 'class="r"'), d[7], str(d[8]), str(d[9]), (f'<b class="fc-red">{d[10]}</b>' if d[10] else '0'), btn('수정', 'btn-white mini', 'proposal_doc_form.html') + ' ' + btn('제안서', 'btn-white mini', '../proposal/index.html') + ' ' + btn('리포트', 'btn-navy mini', 'proposal_report.html')])
inner = search_bar(['<div class="inline">' + inp(typ='date', cls='sm') + '<span>~</span>' + inp(typ='date', cls='sm') + '</div>', ['진행 전체'] + list(pst), ['수신 전체', '수신전', '수신완료'], ['담당 전체', '유양희', '김기태']], '업체명, 담당자, 연락처, 이메일, 제목')
inner += list_info(31, '이달 발송 <b>11</b> · 수신 <b>6</b> · 문의 <b class="fc-red">2</b>')
inner += table(['진행', '번호', '발송일', '수신', '업체 / 제목', '제안금액', '발송자', '조회', '공유', '문의', '관리'], rows, check=True)
inner += list_btn(btn('선택삭제', 'btn-red-line small'), btn('제안서 작성', 'btn-main small', 'proposal_doc_form.html'))
inner += paging()
body = stats([('이달 발송', '11', '건', True), ('수신(열람)', '6', '건'), ('공유', '4', '회'), ('문의 전환', '2', '건')])
body += box('제안서 목록', inner, '제안서는 파일이 아니라 DB 내용으로 만든 HTML 페이지 — 링크로 발송, 열람 시 수신 기록, PDF 다운로드 가능')
page('proposal_doc_list.html', '제안서', 'estimate', body, actions=btn('제안서 작성', 'btn-main', 'proposal_doc_form.html'))

# ---------------- 제안서 작성 ----------------
gen_info = form_table([
    ('제안번호', '<span class="readonly">PR2026-0031 (자동)</span>', '제안일자', inp(typ='date', cls='sm', val='2026-12-13')),
    ('제안 업체', '<div class="inline">' + inp('', '니즈앤 (P2026-0015)', 'md') + btn('타겟 검색', 'btn-white small') + '</div>', '담당 직원', sel(['유양희', '김기태'])),
    ('담당자명', inp('', '', 'sm'), '담당자 연락처', inp('', '', 'sm')),
    ('담당자 이메일', inp('', 'info@neezn.com', 'md'), '템플릿', sel(['홈페이지 제작 제안서', '홈페이지 리뉴얼 제안서', '쇼핑몰 구축 제안서', 'ERP 도입 제안서', '회사소개서'], 'md') + ' ' + btn('불러오기', 'btn-white small')),
    ('제안서 제목', '<div class="inline">' + inp('', '니즈앤 글로벌 콘텐츠 세일즈 · 굿즈 · 커머스 3종 사이트 제안', 'lg') + ai_btn() + '</div>'),
    ('진행상태', '<div class="chk-group"><label><input type="radio" name="st" checked> 임시저장</label><label><input type="radio" name="st"> 발송대기</label><label><input type="radio" name="st"> 발송완료</label><label><input type="radio" name="st"> 취소</label></div>', '수신상태', '<span class="readonly">수신전 (열람 시 자동)</span>'),
    ('메모', inp('', '12/07 메일 회신 — 굿즈 시안 먼저 보고 싶다고 함', 'lg')),
], col2=True)

dev_info = form_table([
    ('개발기간', '<div class="chk-group"><label><input type="radio" name="pd" checked> 1~2개월</label><label><input type="radio" name="pd"> 2~3개월</label><label><input type="radio" name="pd"> 3~6개월</label><label><input type="radio" name="pd"> 협의</label></div>', '하자보수', '<div class="chk-group"><label><input type="radio" name="wr" checked> 1년</label><label><input type="radio" name="wr"> 2년</label><label><input type="radio" name="wr"> 3년</label><label><input type="radio" name="wr"> 협의</label></div>'),
    ('서버환경', inp('', 'PHP 8.1 / MySQL 8 / Linux', 'md'), '사용 솔루션', inp('', '이지워크 CMS', 'md')),
    ('디바이스', '<div class="chk-group"><label><input type="checkbox" checked> 반응형웹</label><label><input type="checkbox"> PC</label><label><input type="checkbox"> Mobile</label><label><input type="checkbox"> iOS</label><label><input type="checkbox"> Android</label></div>', '언어', '<div class="chk-group"><label><input type="checkbox" checked> 국문</label><label><input type="checkbox" checked> 영문</label><label><input type="checkbox"> 중문</label><label><input type="checkbox"> 일문</label></div>'),
    ('포함사항', '<textarea style="height:60px">기획·디자인·반응형 퍼블리싱·관리자·게시판 5개·1년 호스팅·도메인 1개</textarea>', '불포함사항', '<textarea style="height:60px">원고·사진 촬영·영상 제작·다국어 번역</textarea>'),
    ('요구사항', '<textarea style="height:60px">글로벌 바이어 대상 영문 콘텐츠 세일즈 페이지, 굿즈 카탈로그(PDF 다운로드), 자사몰</textarea>', '벤치마킹', '<textarea style="height:60px">https://example-global.com\nhttps://example-goods.kr</textarea>'),
], col2=True)
sec_prop = ''
for k, v in [('기획', '현 사이트는 영문 미지원·모바일 깨짐 상태입니다. 바이어가 가장 먼저 찾는 "작품 라인업 → 판권 문의" 동선을 1뎁스로 올리고, 굿즈는 카탈로그와 자사몰을 분리해 B2B·B2C를 나눕니다.'), ('디자인', '콘텐츠 IP가 주인공이 되도록 흰 배경 + 키비주얼 중심. 굿즈 카탈로그는 썸네일 그리드, 커머스는 상품 중심 레이아웃.'), ('프로그램', '이지워크 CMS 기반 3개 사이트 통합 관리자 · 굿즈 PDF 자동 생성 · 자사몰 PG(토스) · 영문 자동 전환')]:
    sec_prop += f'\t<tr><th>{k} 제안내용</th><td><div class="inline mb10">{ai_btn("AI로 " + k + " 제안 작성")}<span class="fs-xs fc-gray">타겟 업체 정보 + 회사정보 + 선택한 레퍼런스를 바탕으로 초안 생성</span></div><textarea style="height:90px">{v}</textarea></td></tr>\n'
    sec_prop += f'\t<tr><th>{k} 제안이미지</th><td><div class="inline"><div class="filebox"><input type="text" class="upload-name" readonly><label class="btn-white" for="f-{k}">파일 선택</label><input type="file" id="f-{k}" multiple></div>{btn("포트폴리오에서 선택", "btn-white small")}</div></td></tr>\n'
sec_prop = '\t<table class="form-table">\n' + sec_prop + '\t</table>\n'

menu_txt = '''대메뉴1 | 1,000,000 | 디자인 | http://naver.com | 메인 컨설팅, 프로젝트 관리
대메뉴2 | 1,000,000 | 프로그램 | http://naver.com | 검색+리스트
대메뉴3
- 중메뉴1
  - 소메뉴1 | 1,000,000 | 디자인 | | 고급 디자인 페이지
  - 소메뉴2 | 1,000,000 | 디자인 | | 고급 디자인 페이지
- 중메뉴2 | 1,000,000 | 프로그램 | http://naver.com
- 중메뉴3 | 1,000,000 | 프로그램 | | API 연동, 참고 : http://naver.com'''
menu_tbl = table(['1Depth', '2Depth', '3Depth', '금액', '타입', '링크', '설명'], [
    [('대메뉴1', 'class="l"'), '', '', ('1,000,000', 'class="r"'), badge('디자인', 'line'), '<a href="#" class="fc-main">링크</a>', ('메인 컨설팅, 프로젝트 관리', 'class="l"')],
    [('대메뉴2', 'class="l"'), '', '', ('1,000,000', 'class="r"'), badge('프로그램', 'navy'), '<a href="#" class="fc-main">링크</a>', ('검색+리스트', 'class="l"')],
    [('대메뉴3', 'class="l"'), '', '', '', '', '', ''],
    ['', ('중메뉴1', 'class="l"'), '', '', '', '', ''],
    ['', '', ('소메뉴1', 'class="l"'), ('1,000,000', 'class="r"'), badge('디자인', 'line'), '', ('고급 디자인 페이지', 'class="l"')],
    ['', '', ('소메뉴2', 'class="l"'), ('1,000,000', 'class="r"'), badge('디자인', 'line'), '', ('고급 디자인 페이지', 'class="l"')],
    ['', ('중메뉴2', 'class="l"'), '', ('1,000,000', 'class="r"'), badge('프로그램', 'navy'), '<a href="#" class="fc-main">링크</a>', ''],
    ['', ('중메뉴3', 'class="l"'), '', ('1,000,000', 'class="r"'), badge('프로그램', 'navy'), '', ('API 연동, 참고 : <a href="#" class="fc-main">http://naver.com</a>', 'class="l"')],
])
site_detail = '''\t<div class="menu-edit">
\t\t<div>
\t\t\t<div class="inline mb10">''' + ai_btn('AI로 메뉴 구성 제안') + sel(['업종 템플릿', '제조업 기본', '병원 기본', '교육 기본', '쇼핑몰 기본'], 'md') + '''</div>
\t\t\t<textarea style="height:200px;font-family:monospace">''' + menu_txt + '''</textarea>
\t\t\t<div class="list-btn"><div class="left">''' + btn('적용', 'btn-navy small') + btn('리셋', 'btn-white small') + '''</div><div class="right fs-xs fc-gray">합계 <b>7,000,000</b>원</div></div>
\t\t\t<ul class="help-rule fs-xs fc-gray">
\t\t\t\t<li>3뎁스까지 · 공백 없으면 대메뉴, "- " 중메뉴, "  - " 소메뉴</li>
\t\t\t\t<li>항목은 " | "로 구분 : 메뉴명 | 금액 | 타입 | 링크 | 설명</li>
\t\t\t\t<li>하위 메뉴가 있으면 상위는 금액·타입·링크·설명 미노출 · 링크·http 단어는 새창</li>
\t\t\t</ul>
\t\t</div>
\t\t<div>
\t\t\t<p class="fs-xs fc-gray mb10">적용 결과 (제안서에 이 표로 노출)</p>
''' + menu_tbl + '''\t\t</div>
\t</div>
'''
server_detail = form_table([
    ('웹호스팅', '<div class="chk-group"><label><input type="radio" name="hs" checked> 2G</label><label><input type="radio" name="hs"> 3G</label><label><input type="radio" name="hs"> 5G</label><label><input type="radio" name="hs"> 10G</label><label class="ml10"><input type="checkbox" checked> 1년 무료지원</label></div>', '도메인', '<div class="chk-group"><label><input type="radio" name="dm" checked> 1개</label><label><input type="radio" name="dm"> 2개</label><label><input type="radio" name="dm"> 3개</label><label class="ml10"><input type="checkbox" checked> 1년 무료지원</label></div>'),
    ('부가서비스', '<div class="chk-group"><label><input type="checkbox" checked> PG</label><label><input type="checkbox" checked> 보안서버(SSL)</label><label><input type="checkbox"> 알림톡</label><label><input type="checkbox"> 문자(SMS)</label></div>', '전자결제', '<div class="chk-group"><label><input type="checkbox"> 나이스페이</label><label><input type="checkbox"> 이니시스</label><label><input type="checkbox"> KCP</label><label><input type="checkbox" checked> 토스</label></div>'),
], col2=True)
price = form_table([
    ('총금액', '<div class="inline">' + inp('', '17,000,000', 'sm') + '<span>원 (메뉴 합계 7,000,000 + 개발·디자인 10,000,000)</span></div>', '부가세', '<div class="inline">' + inp('', '1,700,000', 'sm') + '<span>원 (10% 자동)</span></div>'),
    ('프로모션 할인', '<div class="inline">' + inp('', '-1,000,000', 'sm') + '<span>원</span>' + inp('', '연말 계약 시', 'md', '할인 사유') + '</div>', '최종 제안금액', '<b class="fc-main" style="font-size:18px">17,700,000원</b> <span class="fs-xs fc-gray">(VAT 포함)</span>'),
], col2=True)

def pf_grid(items, selected=False):
    out = '\t<ul class="pf-grid">\n'
    for n, ind in items:
        out += f'\t\t<li{" class=on" if selected else ""}><a href="#">{THUMB}<b>{n}</b><small>{ind}</small></a></li>\n'
    return out + '\t</ul>\n'
have = [('호랑이굴 엔터테인먼트', '엔터·콘텐츠'), ('제이원더', '방송 제작'), ('위매드', '드라마 제작'), ('베이스스토리', 'IP 스튜디오'), ('뉴유니버스', '콘텐츠'), ('하일카논', '브랜드·쇼핑몰'), ('넥스필 유럽', '영문 사이트'), ('더랩샵', '쇼핑몰')]
chosen = [('호랑이굴 엔터테인먼트', '엔터·콘텐츠'), ('하일카논', '브랜드·쇼핑몰'), ('넥스필 유럽', '영문 사이트')]
ref = '''\t<div class="ref-pick">
\t\t<div>
\t\t\t<div class="search-bar">''' + sel(['업종 전체', '엔터·콘텐츠', '제조', '병원', '교육', '쇼핑몰'], 'sm') + '''<input type="text" class="grow" placeholder="사이트명, 태그, 설명"><button type="button" class="btn-navy small">검색</button></div>
\t\t\t<p class="fs-xs fc-gray mb10">보유 레퍼런스 <b>142</b>건 — 클릭하면 오른쪽으로 · ''' + ai_btn('AI 추천 (업종 유사도)') + '''</p>
''' + pf_grid(have) + paging() + '''\t\t</div>
\t\t<div>
\t\t\t<p class="fs-xs fc-gray mb10">선택된 레퍼런스 <b>3</b>건 — 제안서 "포트폴리오" 섹션에 노출 · 클릭하면 제외</p>
''' + pf_grid(chosen, True) + '''\t\t</div>
\t</div>
'''
send = form_table([
    ('알림 방법', '<div class="chk-group"><label><input type="checkbox" checked> 이메일</label><label><input type="checkbox" checked> 알림톡</label><label><input type="checkbox"> 문자</label></div>'),
    ('메일 제목', '<div class="inline">' + inp('', '[이지워크] 니즈앤 3종 사이트 제안서를 보내드립니다', 'lg') + ai_btn() + '</div>'),
    ('메일 내용', '<textarea style="height:90px">안녕하세요, 니즈앤 담당자님. 지난 통화에서 말씀 주신 글로벌 세일즈·굿즈·커머스 3종 사이트 제안서를 아래 링크로 보내드립니다. 링크를 열면 제안 내용과 포트폴리오를 바로 보실 수 있고 PDF로도 받으실 수 있습니다.\n{제안서 링크}</textarea>'),
    ('알림톡 내용', '<textarea style="height:60px">[이지워크] 니즈앤님께 홈페이지 제안서를 보내드립니다. {제안서 링크}</textarea>'),
    ('문자 내용', '<textarea style="height:50px">[이지워크] 제안서 {제안서 링크}</textarea>'),
    ('제안서 링크', '<span class="readonly">https://erp.easywork.kr/p/aB3kZ9 (발송 시 생성 · 열람 시 수신 기록 · 유효 30일)</span>'),
])
SECS = ['회사소개', '현 사이트 진단', '기획·디자인·프로그램 제안', '메뉴 구성·금액', '서버·부가', '최종 금액', '레퍼런스(포트폴리오)', '연혁·납품사례', '문의 폼']
TEMPLATES = [  # (코드, 이름, 용도, 포함 섹션)
    ('tpl_quote', '간단 견적서', '견적', ['메뉴 구성·금액', '최종 금액', '문의 폼']),
    ('tpl_quote_full', '상세 견적서', '견적', ['회사소개', '메뉴 구성·금액', '서버·부가', '최종 금액', '레퍼런스(포트폴리오)', '문의 폼']),
    ('tpl_web_renew', '홈페이지 리뉴얼 제안서', '제안', SECS),
    ('tpl_web_new', '홈페이지 제작 제안서', '제안', [x for x in SECS if x != '현 사이트 진단']),
    ('tpl_shop', '쇼핑몰 구축 제안서', '제안', SECS),
    ('tpl_hospital', '병원 홈페이지 제안서', '제안', SECS),
    ('tpl_erp', 'ERP 도입 제안서', '제안', [x for x in SECS if x != '메뉴 구성·금액']),
    ('tpl_company', '회사소개서', '공용', ['회사소개', '레퍼런스(포트폴리오)', '연혁·납품사례']),
]

def doc_compose(mode):
    """문서 구성 = 템플릿 선택 (버튼) → 포함 섹션 체크가 따라옴"""
    full = mode == 'proposal'
    secs = [(n, True) for n in SECS]
    use = ('제안', '공용') if full else ('견적', '공용')
    tpls = [t for t in TEMPLATES if t[2] in use]
    cur = tpls[0]
    chk = ''.join(f'<label><input type="checkbox" data-sec="{n}"{" checked" if n in cur[3] else ""}> {n}</label>' for n, _ in secs)
    presets = '<div class="btn-toggle" data-doc-preset>' + ''.join(f'<button type="button"{" class=on" if t is cur else ""} data-secs="{"|".join(t[3])}">{t[1]}</button>' for t in tpls) + '</div>' + btn('템플릿 관리', 'btn-white small ml10', 'proposal_template.html')
    return box('문서 구성', form_table([('템플릿', '<div class="inline">' + presets + '</div><span class="help">템플릿을 고르면 포함 섹션·기본 문구가 채워집니다 · 아래에서 섹션을 더하거나 빼면 이 문서에만 적용</span>'), ('포함 섹션', '<div class="chk-group">' + chk + '</div><span class="help">체크한 섹션만 HTML·PDF에 나갑니다 · 아래 입력 박스도 체크에 맞춰 열립니다</span>')]), '견적서와 제안서는 같은 문서 — 섹션 구성만 다름')

def build_doc_form(mode):
    inbound = mode == 'estimate'
    head = form_table([
        ('문서번호', '<span class="readonly">' + ('E2026-0088' if inbound else 'PR2026-0031') + ' (자동)</span>', '작성일', inp(typ='date', cls='sm', val='2026-12-13')),
        ('연결', '<div class="inline">' + (inp('', 'I2026-0192 · 케미코무역 홈페이지 제작 문의', 'md') + btn('문의 검색', 'btn-white small') if inbound else inp('', '니즈앤 (P2026-0015)', 'md') + btn('타겟 검색', 'btn-white small')) + '</div><span class="help">' + ('견적관리 문의에서 열면 자동 연결 · 고객·연락처·요구사항이 아래에 채워짐' if inbound else '제안관리 타겟에서 열면 자동 연결') + '</span>', '담당', sel(['유양희', '김기태'])),
        ('수신', '<div class="inline">' + inp('', '한OO' if inbound else '', 'sm', '담당자') + inp('', 'chemiko@naver.com' if inbound else 'info@neezn.com', 'md', '이메일') + inp('', '010-1111-2222' if inbound else '', 'sm', '휴대전화') + '</div>'),
        ('제목', '<div class="inline">' + inp('', '케미코무역 홈페이지 제작 견적·제안서' if inbound else '니즈앤 글로벌 콘텐츠 세일즈 · 굿즈 · 커머스 3종 사이트 제안', 'lg') + ai_btn() + '</div>', '템플릿', sel(['홈페이지 제작 제안서', '홈페이지 리뉴얼 제안서', '쇼핑몰 구축 제안서', 'ERP 도입 제안서', '회사소개서'], 'md') + ' ' + btn('불러오기', 'btn-white small')),
        ('버전', ('<b>v4</b> <span class="fs-xs fc-gray">· v3(4,840,000 · 12-13 발송 · 열람 2회) 복사본 — 발송하면 v3는 "대체됨"</span>' if inbound else '<b>v1</b>') + '<div class="inline mt10">' + inp('', '', 'lg', '변경 사항 메모 (예: 게시판 1개 추가, 호스팅 1년 무상)') + '</div>', '유효기간', inp(typ='date', cls='sm', val='2027-01-12')),
        ('진행상태', '<div class="chk-group"><label><input type="radio" name="st" checked> 임시저장 (자유 수정)</label><label><input type="radio" name="st"> 발송대기</label><label><input type="radio" name="st"> 발송완료 (고정)</label><label><input type="radio" name="st"> 취소</label></div><span class="help">발송 후엔 내용이 잠기고, 고치려면 "수정 견적서 작성"으로 새 버전</span>'),
        ('메모', inp('', '12/12 전화 상담 — 예산 400 정도, 1월 중 시안 희망' if inbound else '12/07 메일 회신 — 굿즈 시안 먼저 보고 싶다고 함', 'lg')),
    ], col2=True)
    b = '<form data-demo>\n' + box('기본 정보', head) + doc_compose('estimate' if inbound else 'proposal')
    b += box('개발 정보', dev_info)
    b += box('제안 내용 (기획 · 디자인 · 프로그램)', sec_prop, 'AI 초안 → 직원이 다듬어서 확정 · 간단 견적이면 건너뜀')
    b += box('홈페이지 상세 내역 (메뉴 구성 · 금액)', site_detail, '텍스트로 메뉴 트리 입력 → 표로 변환')
    b += box('서버 상세', server_detail)
    b += box('최종 금액', price)
    b += box('레퍼런스 (포트폴리오)', ref, '보유 포트폴리오에서 이 업체에 맞는 것만 골라 넣기')
    b += box('발송', send)
    b += '<div class="form-btn">' + btn('목록', 'btn-white', 'estimate_list.html' if inbound else 'proposal_doc_list.html') + '<button type="submit" class="btn-white">임시저장</button>' + btn('미리보기 (HTML)', 'btn-navy', '../proposal/index.html') + btn('PDF', 'btn-white') + '<button type="submit" class="btn-main">발송하기</button></div>\n</form>\n'
    return b
page('proposal_doc_form.html', '제안서 작성', 'estimate', build_doc_form('proposal'))
page('estimate_form.html', '견적·제안서 작성', 'inquiry', build_doc_form('estimate'), h2_small='문의에 연결 · 간단 견적서 ↔ 상세 제안서 같은 문서')

# ---------------- 리포트 (수신·조회·공유·문의) ----------------
vh = '''\t<div class="box">
\t\t<div class="view-head">
\t\t\t<div class="inline mb10">''' + badge('발송완료', 'blue') + badge('수신완료', 'green') + '''<span class="fc-gray fs-xs">PR2026-0029 · 발송 2026-12-10 09:12 · 유양희</span></div>
\t\t\t<h3>대한금속 제조업 홈페이지 제작 제안</h3>
\t\t\t<div class="meta"><span><b>수신</b> 박OO 부장 · 010-2222-3333 · park@daehanmetal.co.kr</span><span><b>제안금액</b> 5,500,000원</span><span><b>링크</b> <a href="../proposal/index.html" class="fc-main">erp.easywork.kr/p/Qx72Lm</a></span></div>
\t\t</div>
\t</div>
'''
left = box('발송 내역', table(['일시', '채널', '수신', '결과'], [['12-10 09:12', badge('이메일', 'line'), 'park@daehanmetal.co.kr', badge('전달', 'green')], ['12-10 09:12', badge('알림톡', 'line'), '010-2222-3333', badge('전달', 'green')], ['12-12 10:00', badge('이메일', 'line'), 'park@daehanmetal.co.kr', badge('재발송', 'blue')]]))
left += box('조회 기록 <small>총 7회 · 최초 12-10 14:40</small>', table(['#', '일시', 'IP', '기기', '체류'], [['7', '12-12 11:05', '211.123.45.67', 'PC · Chrome', '4분 12초'], ['6', '12-12 10:31', '211.123.45.67', 'PC · Chrome', '1분 03초'], ['5', '12-11 18:20', '175.223.10.9', '모바일 · Safari', '2분 40초'], ['4', '12-11 09:02', '211.123.45.67', 'PC · Chrome', '6분 55초'], ['3', '12-10 16:10', '211.123.45.68', 'PC · Edge', '3분 20초'], ['2', '12-10 14:52', '211.123.45.67', 'PC · Chrome', '0분 40초'], ['1', '12-10 14:40', '211.123.45.67', 'PC · Chrome', '5분 10초']]), '다른 IP(…68, 175…)는 내부 공유로 추정')
left += box('공유 기록 <small>총 2회</small>', table(['일시', '방식', 'IP'], [['12-10 16:05', '링크 복사', '211.123.45.67'], ['12-11 09:10', '카카오톡 공유', '211.123.45.67']]))
left += box('문의 <small>1건</small>', '''\t<ul class="comment-list">
\t\t<li><span class="who">박OO<small>제안서 문의 폼</small></span><span>제품 DB를 엑셀로 일괄 등록할 수 있나요? 300개 정도 됩니다. 미팅 가능한 날짜 알려주세요.</span><span class="date">12-12 11:08</span></li>
\t</ul>
\t<div class="list-btn"><div class="left">''' + btn('견적관리로 전환', 'btn-navy small', 'inquiry_view.html') + btn('답변 메일', 'btn-white small') + '''</div></div>
''')
side = box('요약', form_table([('진행', badge('발송완료', 'blue')), ('수신', badge('수신완료', 'green') + ' 12-10 14:40'), ('조회 / 공유 / 문의', '<b>7</b> / <b>2</b> / <b class="fc-red">1</b>'), ('PDF 다운로드', '2회'), ('링크 유효', '~2027-01-09'), ('타겟', '<a href="proposal_form.html" class="fc-main">대한금속 (P2026-0012)</a>')]))
side += box('처리', '<div style="padding:12px 16px;display:grid;gap:6px">' + btn('제안서 보기', 'btn-white', '../proposal/index.html') + btn('제안서 재발송', 'btn-navy') + btn('수정', 'btn-white', 'proposal_doc_form.html') + btn('링크 만료', 'btn-red-line') + '</div>', nopad=True)
body = vh + '<div class="grid-side">\n<div>\n' + left + '</div>\n<div>\n' + side + '</div>\n</div>\n'
page('proposal_report.html', '제안서 리포트', 'estimate', body)

# ---------------- 홍보 발송 (타겟 그룹 일괄) ----------------
rows = [
    [badge('대기', 'gray'), 'C2026-012', '-', ('12월 제조업 리뉴얼 홍보', 'class="l"'), '제조업 (비반응형) · 48곳', badge('홈페이지 리뉴얼 제안서', 'line'), '유양희', '-', '-', '-', btn('보기', 'btn-white mini', attrs='data-pop="#pop-promo"') + ' ' + btn('발송', 'btn-navy mini')],
    [badge('발송', 'blue'), 'C2026-011', '12-01 10:00', ('12월 병원 홈페이지 홍보', 'class="l"'), '병원·의원 · 32곳', badge('병원 홈페이지 제안서', 'line'), '김기태', '12', '3', '<b class="fc-red">2</b>', btn('보기', 'btn-white mini', attrs='data-pop="#pop-promo"') + ' ' + btn('리포트', 'btn-navy mini', 'proposal_report.html')],
    [badge('발송', 'blue'), 'C2026-010', '11-15 09:30', ('11월 교육기관 홍보', 'class="l"'), '학원·교육 · 60곳', badge('회사소개서', 'line'), '김기태', '21', '5', '1', btn('보기', 'btn-white mini', attrs='data-pop="#pop-promo"') + ' ' + btn('리포트', 'btn-navy mini', 'proposal_report.html')],
    [badge('보류', 'orange'), 'C2026-009', '-', ('ERP 도입 제안 (기존 고객)', 'class="l"'), '유지보수 고객 · 86곳', badge('ERP 도입 제안서', 'line'), '유양희', '-', '-', '-', btn('보기', 'btn-white mini', attrs='data-pop="#pop-promo"')],
]
inner = search_bar([['상태 전체', '대기', '발송', '보류', '취소'], ['담당 전체', '유양희', '김기태']], '제목, 타겟')
inner += list_info(12, '이달 발송 <b>2</b>건 · 수신처 <b>92</b>곳 · 조회 <b>33</b> · 문의 <b class="fc-red">3</b>')
inner += table(['상태', '번호', '발송일', '제목', '타겟', '제안서 종류', '발송자', '조회', '공유', '문의', '관리'], rows, check=True)
inner += list_btn(btn('선택삭제', 'btn-red-line small'), btn('홍보 등록', 'btn-main small', attrs='data-pop="#pop-promo"'))
pop = popup('pop-promo', '홍보 등록', '<form data-demo>' + form_table([
    ('진행상태', '<div class="chk-group"><label><input type="radio" name="ps" checked> 대기</label><label><input type="radio" name="ps"> 발송</label><label><input type="radio" name="ps"> 보류</label><label><input type="radio" name="ps"> 취소</label></div>', '발송 직원', sel(['유양희', '김기태'])),
    ('안내 방법', '<div class="chk-group"><label><input type="checkbox" checked> 이메일</label><label><input type="checkbox"> 알림톡</label><label><input type="checkbox"> 문자</label></div>', '제안서 종류', sel(['홈페이지 리뉴얼 제안서', '홈페이지 제작 제안서', '쇼핑몰 구축 제안서', 'ERP 도입 제안서', '회사소개서', '병원 홈페이지 제안서'], 'md')),
    ('제목', inp('', '12월 제조업 리뉴얼 홍보', 'lg')),
    ('타겟', '<div class="inline">' + sel(['타겟 그룹 선택', '제조업 (비반응형) · 48곳', '병원·의원 · 32곳', '학원·교육 · 60곳', '유지보수 고객 · 86곳'], 'md') + btn('타겟 관리', 'btn-white small', 'proposal_list.html') + '</div><textarea style="height:60px;margin-top:6px" placeholder="직접 입력 — 이메일 또는 휴대전화, 줄바꿈 구분"></textarea><p class="fs-xs fc-gray mt10">수신 <b>48</b>곳 · 중복·수신거부 자동 제외</p>'),
    ('내용', '<div class="inline mb10">' + ai_btn('AI 초안 (타겟 업종 기준)') + '</div><textarea style="height:100px">제조업 홈페이지, 아직 모바일에서 깨지나요? 이지워크가 30일 안에 반응형으로 새로 만들어 드립니다. 아래 제안서를 확인해 보세요.\n{제안서 링크}</textarea>'),
    ('메모', inp('', '', 'lg')),
], col2=True) + '</form>', foot='<button type="button" class="btn-white" data-pop-close>닫기</button><button type="button" class="btn-white">임시저장</button><button type="button" class="btn-main">보내기</button>', size='md')
body = stats([('홍보 캠페인', '12', '건', True), ('이달 발송', '2', '건'), ('누적 수신처', '640', '곳'), ('문의 전환율', '3.2', '%')])
body += box('홍보 발송 목록', inner, '타겟 그룹에 같은 제안서(HTML)를 일괄 발송 — 수신처마다 개별 링크라 누가 열었는지 각각 기록')
page('proposal_promo.html', '홍보 발송', 'estimate', body, actions=btn('홍보 등록', 'btn-main', attrs='data-pop="#pop-promo"'), extra_pop=pop)

# ---------------- 템플릿 (= 섹션 구성 + 기본 문구 + 발송 문구) ----------------
rows = [[badge('사용', 'green'), badge(u, 'navy' if u == '제안' else ('blue' if u == '견적' else 'line')), (n, 'class="l"'), (' · '.join(sc), 'class="l"'), f'{len(sc)}개', btn('수정', 'btn-white mini', attrs='data-pop="#pop-tpl"') + ' ' + btn('복사', 'btn-white mini')] for c, n, u, sc in TEMPLATES]
inner = table(['상태', '용도', '템플릿명', '포함 섹션 (순서대로)', '섹션 수', '관리'], rows) + list_btn(btn('+ 템플릿 추가', 'btn-white small', attrs='data-pop="#pop-tpl"'), '')
sec_rows = ''.join(f'<li><i class="ti ti-grip-vertical fc-gray"></i><label><input type="checkbox" checked> {n}</label></li>' for n in SECS) + '<li class="add">' + btn('+ 자유 섹션 추가 (제목 + 내용)', 'btn-white small') + '</li>'
pop = popup('pop-tpl', '템플릿 · 홈페이지 리뉴얼 제안서', '<form data-demo>' + tabs([
    ('tp0', '포함 섹션', form_table([('용도', '<div class="chk-group"><label><input type="radio" name="tu"> 견적</label><label><input type="radio" name="tu" checked> 제안</label><label><input type="radio" name="tu"> 공용</label></div><span class="help">견적서 작성에는 견적·공용, 제안서 작성에는 제안·공용 템플릿이 버튼으로 나옵니다</span>'), ('섹션 · 순서', '<ul class="sec-order">' + sec_rows + '</ul><span class="help">체크한 섹션만 문서에 나가고, 드래그로 순서를 바꿉니다 · 섹션 종류는 고정, 자유 섹션은 제목+에디터</span>')])),
    ('tp1', '기본', form_table([('코드', inp('', 'tpl_web_renew', 'sm'), '템플릿명', inp('', '홈페이지 리뉴얼 제안서', 'md')), ('대상 업종', '<div class="chk-group"><label><input type="checkbox" checked> 전 업종</label><label><input type="checkbox"> 제조</label><label><input type="checkbox"> 병원</label><label><input type="checkbox"> 교육</label><label><input type="checkbox"> 유통</label></div>', '사용', '<div class="chk-group"><label><input type="checkbox" checked> 사용</label></div>'), ('섹션 구성', '<div class="chk-group"><label><input type="checkbox" checked> 회사소개</label><label><input type="checkbox" checked> 현 사이트 진단</label><label><input type="checkbox" checked> 기획·디자인·프로그램 제안</label><label><input type="checkbox" checked> 메뉴 구성·금액</label><label><input type="checkbox" checked> 서버·부가</label><label><input type="checkbox" checked> 포트폴리오</label><label><input type="checkbox" checked> 연혁·납품사례</label><label><input type="checkbox" checked> 문의 폼</label></div>')], col2=True)),
    ('tp2', '기본 문구', form_table([('기획', '<textarea style="height:70px">현재 사이트는 {진단 요약}. {업체명}의 {업종} 특성에 맞춰 …</textarea>'), ('디자인', '<textarea style="height:70px">…</textarea>'), ('프로그램', '<textarea style="height:70px">이지워크 CMS 기반 …</textarea>'), ('AI 지시문', '<textarea style="height:70px">타겟 업체의 업종·현 사이트 상태·요구사항과 회사정보, 선택된 레퍼런스를 참고해 각 섹션을 존댓말 3~5문장으로 작성. 과장 금지, 숫자는 입력값만 사용.</textarea>')])),
    ('tp3', '메뉴 템플릿', '<textarea style="height:160px;font-family:monospace">회사소개\n- 인사말\n- 연혁\n- 오시는길\n제품소개 | | 프로그램 | | 카테고리·검색\n고객지원\n- 공지사항 | | 프로그램\n- 문의하기 | | 프로그램</textarea>'),
    ('tp4', '발송 문구', form_table([('메일 제목', inp('', '[이지워크] {업체명} 홈페이지 리뉴얼 제안서', 'lg')), ('메일 내용', '<textarea style="height:80px">안녕하세요, {업체명} {담당자명}님. …\n{제안서 링크}</textarea>'), ('알림톡', '<textarea style="height:50px">[이지워크] {업체명}님께 제안서를 보내드립니다. {제안서 링크}</textarea>'), ('문자', '<textarea style="height:40px">[이지워크] 제안서 {제안서 링크}</textarea>')])),
]) + '</form>', size='lg')
body = box('견적서·제안서 템플릿', inner, '템플릿 = 포함 섹션 + 기본 문구 + 메뉴 템플릿 + 발송 문구 · 작성 화면의 구성 버튼이 이 목록입니다') + box('치환자', table(['치환자', '내용', '출처'], [['{업체명} {담당자명} {담당자이메일}', '타겟 업체 정보', '제안 업체'], ['{진단 요약} {현재사이트}', '현 사이트 상태', '제안 업체'], ['{회사명} {대표자} {설립연도} {납품건수}', '회사 정보', '회사 정보'], ['{제안서 링크} {PDF 링크}', '발송 시 생성', '시스템'], ['{최종금액} {개발기간}', '제안서 입력값', '제안서']]))
page('proposal_template.html', '템플릿', 'estimate', body, extra_pop=pop)

# ---------------- 포트폴리오 (레퍼런스) ----------------
pf = [('호랑이굴 엔터테인먼트', '엔터·콘텐츠', 'horangigul.co.kr', '엔터, 아티스트, 영상', '2026-12', 6, True), ('제이원더', '방송 제작', 'jwonder.co.kr', '방송, 콘텐츠, 리뉴얼', '2026-11', 4, True), ('위매드', '드라마 제작', 'wemadenter.com', '드라마, 제작사', '2026-11', 3, True), ('하일카논', '브랜드·쇼핑몰', 'heilkanon.com', '화장품, 쇼핑몰, 브랜드', '2026-10', 9, True), ('넥스필 유럽', '영문 사이트', 'nexfileu.com', '영문, 제조, 필름', '2026-12', 5, True), ('새하늘병원', '병원', 'saehaneul.kr', '병원, 진료안내', '2026-09', 11, True), ('상록호텔조리직업전문학교', '교육', 'sncook.or.kr', '학교, 교육, 과정소개', '2026-08', 7, True), ('소망스터드용접', '제조', 'smstud.com', '제조, 용접, 복구', '2026-09', 2, False)]
rows = [[THUMB, (f'<a href="#" class="tit">{n}</a><span class="sub">{u}</span>', 'class="l"'), badge(ind, 'line'), (tg, 'class="l"'), dt, f'{cnt}회', '<input type="checkbox"' + (' checked' if pub else '') + '>', btn('수정', 'btn-white mini', attrs='data-pop="#pop-pf"') + ' ' + btn('사이트', 'btn-white mini')] for n, ind, u, tg, dt, cnt, pub in pf]
inner = search_bar([['업종 전체', '엔터·콘텐츠', '방송 제작', '병원', '교육', '제조', '브랜드·쇼핑몰', '영문 사이트'], ['노출 전체', '홈페이지 노출', '제안서만']], '사이트명, 태그, 설명')
inner += list_info(142, '제안서에 가장 많이 쓴 레퍼런스 <b>새하늘병원 11회</b>')
inner += table(['이미지', '사이트명 / URL', '업종', '태그', '오픈', '제안 사용', '홈페이지 노출', '관리'], rows, check=True)
inner += list_btn(btn('선택삭제', 'btn-red-line small') + btn('프로젝트에서 가져오기', 'btn-white small', 'project_list.html'), btn('포트폴리오 등록', 'btn-main small', attrs='data-pop="#pop-pf"'))
inner += paging()
pop = popup('pop-pf', '포트폴리오 등록', '<form data-demo>' + form_table([
    ('연결 프로젝트', '<div class="inline">' + inp('', 'P2026-0031 호랑이굴 엔터테인먼트', 'md') + btn('검색', 'btn-white small') + '</div>', '업종', sel(['엔터·콘텐츠', '방송 제작', '병원', '교육', '제조', '브랜드·쇼핑몰', '영문 사이트', '기타'])),
    ('사이트명', inp('', '호랑이굴 엔터테인먼트', 'md'), 'URL', inp('', 'https://horangigul.co.kr', 'md')),
    ('태그', inp('', '엔터, 아티스트, 영상', 'lg', '쉼표 구분 — 제안서 레퍼런스 검색·AI 추천에 사용')),
    ('설명', '<div class="inline mb10">' + ai_btn('AI 설명 작성') + '</div><textarea style="height:70px">엔터테인먼트 소속 아티스트 프로필·영상 중심의 풀스크린 인트로 사이트. 반응형, 그누보드 기반.</textarea>'),
    ('대표 이미지', '<div class="filebox"><input type="text" class="upload-name" readonly value="horangigul_main.jpg"><label class="btn-white" for="pf-img">파일 선택</label><input type="file" id="pf-img"></div><span class="help">PC 캡처 1200×800 권장 · 모바일 캡처 추가 가능</span>'),
    ('작업 범위', '<div class="chk-group"><label><input type="checkbox" checked> 기획</label><label><input type="checkbox" checked> 디자인</label><label><input type="checkbox" checked> 퍼블리싱</label><label><input type="checkbox" checked> 프로그램</label><label><input type="checkbox"> 앱</label></div>', '오픈', inp(typ='date', cls='sm', val='2026-12-01')),
    ('노출', '<div class="chk-group"><label><input type="checkbox" checked> 제안서 레퍼런스</label><label><input type="checkbox" checked> 이지워크 홈페이지 포트폴리오</label><label><input type="checkbox"> 고객사 동의 받음</label></div>'),
], col2=True) + '</form>', size='md')
body = stats([('포트폴리오', '142', '건', True), ('홈페이지 노출', '118', '건'), ('업종', '14', '종'), ('이달 추가', '4', '건')])
body += box('포트폴리오 (레퍼런스)', inner, '제안서의 "레퍼런스 제안"과 이지워크 홈페이지 포트폴리오가 같은 DB')
page('portfolio_list.html', '포트폴리오', 'estimate', body, actions=btn('포트폴리오 등록', 'btn-main', attrs='data-pop="#pop-pf"'), extra_pop=pop)

# ---------------- 회사 정보 (제안서 머리에 들어가는 우리 회사) ----------------
t1 = form_table([
    ('회사명', inp('', '(주)이지워크', 'md'), '대표자', inp('', '유양희', 'sm')),
    ('설립', inp('', '2008', 'sm'), '직원 수', inp('', '3', 'sm')),
    ('주소', inp('', '서울시 금천구 가산디지털1로 168 우림라이온스밸리 A-1311', 'lg')),
    ('전화 / 이메일', '<div class="inline">' + inp('', '02-000-0000', 'sm') + inp('', 'info@easywork.kr', 'md') + '</div>', '홈페이지', inp('', 'https://easywork.kr', 'md')),
    ('한 줄 소개', '<div class="inline">' + inp('', '700여 고객사의 홈페이지·호스팅·유지보수를 책임지는 웹에이전시', 'lg') + ai_btn() + '</div>'),
    ('회사 소개', '<textarea style="height:120px">(주)이지워크는 2008년부터 중소기업·병원·교육기관의 홈페이지를 기획부터 운영까지 책임져 왔습니다. 제작 후 호스팅·도메인·유지보수를 한 곳에서 관리하며, 자체 CMS 이지워크로 …</textarea>'),
    ('강점 (제안서 노출)', '<textarea style="height:70px">제작 + 호스팅 + 유지보수 원스톱 · 700여 고객사 운영 경험 · 자체 CMS · 30일 제작</textarea>'),
    ('로고 / 직인', '<div class="inline"><div class="filebox"><input type="text" class="upload-name" readonly value="logo.png"><label class="btn-white" for="c-logo">로고</label><input type="file" id="c-logo"></div><span class="fs-xs fc-gray">사업자 관리의 로고를 그대로 쓰려면 비워두기</span></div>'),
])
t2 = table(['연도', '월', '내용', '노출', ''], [[inp('', y, 'sm'), inp('', m, 'sm'), inp('', c, 'lg'), '<input type="checkbox" checked>', btn('삭제', 'btn-red-line mini')] for y, m, c in [('2026', '12', '이지워크 ERP 출시 준비'), ('2026', '06', '서버 장애 복구 — 고객사 300곳 서버 이전'), ('2024', '03', '유지보수 고객 500곳 돌파'), ('2020', '01', '자체 CMS 개발 시작'), ('2008', '05', '(주)이지워크 설립')]]) + list_btn(btn('+ 연혁 추가', 'btn-white small'), '')
t3 = form_table([('조직', '<textarea style="height:80px">대표 1 · 기획/디자인 1 · 개발 1 (협력 개발사 2)</textarea>'), ('담당 업무', '<textarea style="height:60px">기획·디자인·퍼블리싱·프로그램·호스팅 운영·유지보수</textarea>'), ('조직도 이미지', '<div class="filebox"><input type="text" class="upload-name" readonly><label class="btn-white" for="c-org">파일 선택</label><input type="file" id="c-org"></div>')])
t4 = table(['연도', '고객사', '내용', '업종', '노출', ''], [[inp('', y, 'sm'), inp('', c, 'md'), inp('', d, 'lg'), sel(['병원', '교육', '제조', '엔터·콘텐츠', '공공·협회'], 'sm'), '<input type="checkbox" checked>', btn('삭제', 'btn-red-line mini')] for y, c, d in [('2026', '국립예술단체연합회', '홈페이지 + 공연일정 시스템 · 연간 유지보수'), ('2026', '한국드라마제작사협회', '협회 홈페이지 · 회원사 관리'), ('2025', '새하늘병원', '병원 홈페이지 · 진료예약'), ('2025', '상록호텔조리직업전문학교', '학교 홈페이지 · 입학상담')]]) + list_btn(btn('+ 납품사례 추가', 'btn-white small') + btn('프로젝트에서 가져오기', 'btn-white small', 'project_list.html'), '')
t5 = table(['구분', '명칭', '발급기관', '일자', '파일', '노출', ''], [[sel(['인증', '수상', '특허', '등록'], 'sm'), inp('', n, 'md'), inp('', o, 'md'), inp(typ='date', cls='sm', val=d), btn('첨부', 'btn-white mini'), '<input type="checkbox" checked>', btn('삭제', 'btn-red-line mini')] for n, o, d in [('제안관리 시스템 특허', '특허청', '2023-01-01'), ('소프트웨어사업자 신고', '한국소프트웨어산업협회', '2015-03-01'), ('벤처기업 확인', '벤처기업협회', '2022-06-01')]]) + list_btn(btn('+ 추가', 'btn-white small'), '')
body = '<form data-demo>\n' + tabs([('ci1', '기업정보', t1), ('ci2', '연혁', t2), ('ci3', '조직현황', t3), ('ci4', '납품사례', t4), ('ci5', '인증·특허', t5)]) + '<div class="form-btn">' + btn('제안서에서 보기', 'btn-white', '../proposal/index.html') + '<button type="submit" class="btn-main">저장</button></div>\n</form>\n'
page('company_profile.html', '회사 정보', 'estimate', body, h2_small='제안서·회사소개서 머리에 자동으로 들어가는 우리 회사 정보')

# ---------------- 영업 통계 ----------------
m = table(['월', '타겟 등록', '제안 발송', '홍보 발송처', '수신(열람)', '열람률', '공유', '문의', '견적 전환', '전환율'], [
    ['2026-12', '9', '11', '48', '6', '55%', '4', '2', '1', '9%'], ['2026-11', '14', '18', '92', '11', '61%', '6', '4', '2', '11%'], ['2026-10', '11', '15', '60', '8', '53%', '3', '2', '1', '7%'], ['2026-09', '8', '9', '0', '5', '56%', '2', '1', '1', '11%'],
])
s = table(['담당', '제안 발송', '수신', '열람률', '문의', '견적 전환', '전환율'], [['유양희', '28', '17', '61%', '5', '3', '11%'], ['김기태', '25', '13', '52%', '4', '2', '8%']])
t = table(['제안서 종류', '발송', '수신', '열람률', '평균 체류', '문의', '전환'], [['홈페이지 리뉴얼 제안서', '41', '25', '61%', '3분 40초', '7', '4'], ['회사소개서', '27', '12', '44%', '1분 50초', '2', '1'], ['홈페이지 제작 제안서', '18', '11', '61%', '4분 10초', '3', '2'], ['병원 홈페이지 제안서', '14', '9', '64%', '5분 02초', '4', '2'], ['쇼핑몰 구축 제안서', '9', '4', '44%', '2분 30초', '1', '0']])
i = table(['업종', '타겟', '발송', '열람률', '문의', '전환'], [['제조', '62', '31', '48%', '4', '2'], ['병원·의원', '40', '22', '64%', '6', '3'], ['교육', '58', '27', '52%', '3', '1'], ['엔터·콘텐츠', '12', '8', '75%', '3', '2'], ['유통·브랜드', '21', '10', '40%', '1', '0']])
body = '<form class="search-bar" data-demo>' + sel(['기간 올해', '최근 3개월', '최근 6개월', '2025'], 'sm') + sel(['담당 전체', '유양희', '김기태'], 'sm') + '<button type="submit" class="btn-navy small">조회</button>' + '</form>'
body += stats([('올해 제안 발송', '53', '건', True), ('열람률', '57', '%'), ('문의 전환', '9', '건'), ('견적 전환', '5', '건')])
body += '<div class="grid-2">' + box('월별', m) + box('담당별', s) + '</div><div class="grid-2">' + box('제안서 종류별', t, '어떤 제안서가 먹히는지') + box('업종별', i, '다음 타겟 발굴 우선순위') + '</div>'
page('proposal_stats.html', '영업 통계', 'estimate', body)

print('gen_admin_7 done')


# ---- 제안 설정 ----
_sw = lambda on=True: '<label class="switch"><input type="checkbox"' + (' checked' if on else '') + '><i></i></label>'
body = '<form data-demo data-autosave>\n' + box('발신 정보', form_table([
    ('발신자명', inp('', '(주)이지워크 제안팀', 'md')),
    ('회신 이메일', inp('', 'proposal@easywork.kr', 'md')),
    ('발신 번호 (알림톡·SMS)', inp('', '02-000-0000', 'sm') + '<span class="help">팝빌에 등록된 번호만 사용 가능</span>'),
])) + box('제안서', form_table([
    ('기본 템플릿', '<div class="inline">' + sel(['홈페이지 리뉴얼 제안', '쇼핑몰 구축 제안', 'ERP 도입 제안'], 'md') + btn('템플릿 관리', 'btn-white small', 'proposal_template.html') + '</div>'),
    ('열람 링크 유효기간', '<div class="inline">' + inp('', '30', 'xs') + '<span>일 · 지나면 "기간 만료" 안내 페이지</span></div>'),
    ('열람 알림', '<div class="chk-group"><label><input type="checkbox" checked> 첫 열람 시 담당자 알림톡</label><label><input type="checkbox"> 재열람도 알림</label></div>'),
    ('PDF', '<div class="chk-group"><label><input type="checkbox" checked> 다운로드 허용</label><label><input type="checkbox" checked> 워터마크 (수신 업체명)</label></div>'),
    ('AI 작성', '<div class="inline">' + _sw() + sel(['Claude', 'GPT', 'Gemini'], 'sm') + '<span>키는 시스템설정 > 연동 > AI API</span></div>'),
])) + box('홍보 발송', form_table([
    ('일 발송 한도', '<div class="inline">' + inp('', '200', 'xs') + '<span>건 · 스팸 신고 방지</span></div>'),
    ('수신 거부 처리', '<div class="chk-group"><label><input type="checkbox" checked> 메일 하단 수신거부 링크</label><label><input type="checkbox" checked> 거부 업체는 타겟 목록에서 자동 제외</label></div>'),
    ('재발송 간격', '<div class="inline"><span>같은 업체에</span>' + inp('', '30', 'xs') + '<span>일 안에 재발송 금지</span></div>'),
])) + '</form>\n'
page('proposal_config.html', '제안 설정', 'estimate', body)
