# -*- coding: utf-8 -*-
"""관리자 2부 : 견적관리(인바운드) / 제안관리(아웃바운드) / AS / 유지보수 / 호스팅·도메인 / SSL·앱"""
from gen_common import *

# ---------------- 견적관리 : 인바운드 (홈페이지로 들어온 문의) ----------------
def inquiry_rows():
    base = [
        ('I2026-0192', '홈페이지', '신규', '2026-12-12', '케미코무역', 'chemiko@naver.com', '한OO', '010-1111-2222', '300~500만', '유양희', '', 1),
        ('I2026-0191', '쇼핑몰', '리뉴얼', '2026-12-11', '덕산종합개발', 'dslab@dslab.co.kr', '정OO', '010-3333-4444', '500만 이상', '유양희', '', 2),
        ('I2026-0190', 'ERP·솔루션', '신규', '2026-12-10', '뉴유니버스', 'nu@newuniverse.kr', '오OO', '010-5555-6666', '미정', '김기태', '', 0),
        ('I2026-0189', '홈페이지', '리뉴얼', '2026-12-09', '제이원더', 'jw@jwonder.co.kr', '윤OO', '010-7777-8888', '300~500만', '유양희', '12-12', 4),
        ('I2026-0188', '홈페이지', '신규', '2026-12-05', '한빛교육그룹', 'pjy@hanbit.co.kr', '박지영', '010-1234-5678', '500만 이상', '유양희', '12-08', 5),
        ('I2026-0187', '앱', '신규', '2026-12-03', '위매드', 'wemad@wemadenter.com', '임OO', '010-9999-0000', '100~300만', '김기태', '12-04', 6),
    ]
    st = ['접수', '상담중', '견적발송', '협의', '계약', '프로젝트 전환', '종료']
    stc = {0: 'gray', 1: 'blue', 2: 'navy', 3: 'orange', 4: 'green', 5: 'green', 6: 'red'}
    rows = []
    for b in base:
        link = btn('프로젝트', 'btn-white mini', 'project_view.html') if b[11] >= 5 else btn('전환', 'btn-navy mini', 'project_form.html')
        est = btn('견적서', 'btn-white mini', 'estimate_form.html') + ' ' + badge('발송', 'green') if b[11] >= 2 else btn('작성', 'btn-white mini', 'estimate_form.html')
        rows.append([pick(st[b[11]], [(n, stc[i]) for i, n in enumerate(st)]), badge(b[1], 'line'), b[2], b[3], (f'<a href="inquiry_view.html" class="tit">{b[4]}</a><span class="sub">{b[5]}</span>', 'class="l"'), b[6], b[7], b[8], b[9], b[10] or '-', link, est])
    return rows

INQ_KIND = '<div class="chk-group">' + ''.join(f'<label><input type="checkbox" checked> {k}</label>' for k in ['홈페이지', '쇼핑몰', 'ERP·솔루션', '앱', '기타']) + '</div>'
hdr = ['진행단계', '구분', '유형', '접수일', '업체명 / 이메일', '고객명', '휴대전화', '예산', '담당', '종료일', '프로젝트', '견적서']
inner = search_bar([['진행단계 전체', '접수', '상담중', '견적발송', '협의', '계약', '프로젝트 전환', '종료'], ['유형 전체', '신규', '리뉴얼', '유지보수', '기타'], ['유입 전체', '홈페이지 폼', '전화', '소개', '네이버', '정부지원'], ['담당 전체', '유양희', '김기태', '묵']], '업체명, 고객명, 이메일, 연락처')
inner += list_info(188, '이달 접수 <b>9</b>건 · 전환율 <b>33%</b>')
inner += table(hdr, inquiry_rows(), check=True)
inner += list_btn(btn('선택삭제', 'btn-red-line small'), btn('문의 직접 등록', 'btn-main small', 'inquiry_view.html'))
inner += paging()
page('inquiry_list.html', '견적문의', 'sales', stats([('이달 접수', '9', '건'), ('상담중', '4', '건'), ('견적 발송', '3', '건'), ('계약 전환', '3', '건', True)]) + box('견적문의 목록', inner, '홈페이지 문의폼·전화로 들어온 인바운드 문의 — 구분(홈페이지·쇼핑몰·ERP·앱)은 체크로 필터'), actions=btn('문의 등록', 'btn-main', 'inquiry_view.html'))

# 견적문의 상세
vh = '''\t<div class="box">
\t\t<div class="view-head">
\t\t\t<div class="inline mb10">''' + badge('상담중', 'blue') + badge('홈페이지', 'line') + badge('신규', 'line') + '''<span class="fc-gray fs-xs">I2026-0192 · 접수 2026-12-12 10:05 · 유입 홈페이지 폼</span></div>
\t\t\t<h3>케미코무역 홈페이지 제작 문의</h3>
\t\t\t<div class="meta"><span><b>고객</b> 한OO · 010-1111-2222 · chemiko@naver.com</span><span><b>예산</b> 300~500만원</span><span><b>희망 오픈</b> 2027-02</span><span><b>담당</b> 유양희</span></div>
\t\t</div>
\t\t<div class="box-body">''' + steps(['접수', '상담중', '견적발송', '협의', '계약', '프로젝트 전환'], 1) + '''</div>
\t</div>
'''
left = form_table([
    ('업체명', inp('', '케미코무역', 'md'), '담당자', inp('', '한OO', 'sm')),
    ('휴대전화', inp('', '010-1111-2222', 'sm'), '일반전화', inp('', '02-555-1234', 'sm')),
    ('이메일', inp('', 'chemiko@naver.com', 'md'), '현재 사이트', inp('', 'chemiko.co.kr', 'md')),
    ('구분', sel(['홈페이지', '쇼핑몰', 'ERP·솔루션', '앱', '기타']), '유형', sel(['신규', '리뉴얼', '유지보수', '기타'])),
    ('예산', sel(['미정', '100~300만', '300~500만', '500만 이상']), '희망 오픈', inp(typ='date', cls='sm', val='2027-02-01')),
    ('페이지 수', sel(['10페이지 이하', '10~20', '20~30', '30 이상']), '유입 경로', sel(['홈페이지 폼', '전화', '소개', '네이버', '정부지원'])),
    ('벤치마킹', inp('', 'https://example.com', 'lg')),
    ('필요 기능', '<div class="chk-group"><label><input type="checkbox" checked> 반응형</label><label><input type="checkbox" checked> 게시판</label><label><input type="checkbox"> 다국어</label><label><input type="checkbox"> 쇼핑몰</label><label><input type="checkbox"> 회원제</label><label><input type="checkbox"> 예약</label></div>'),
    ('문의 내용', '<textarea readonly style="height:120px">화학 원료 무역회사 홈페이지입니다. 영문 페이지도 나중에 추가하고 싶고, 제품 카탈로그를 PDF로 다운로드 받을 수 있게 하고 싶습니다. 티나스타일 사이트처럼 깔끔한 느낌을 원합니다.</textarea>'),
    ('진행단계', '<div class="inline">' + sel(['접수', '상담중', '견적발송', '협의', '계약', '프로젝트 전환', '종료'], 'sm') + sel(['담당 유양희', '김기태', '묵'], 'sm') + inp(typ='date', cls='sm', ph='종료일') + '</div>'),
    ('내부 메모', '<textarea style="height:70px">12/12 전화 상담 — 예산 400 정도, 1월 중 시안 희망. 견적서 12/15까지 발송 예정.</textarea>'),
], col2=True)
cmt = '''\t<ul class="comment-list">
\t\t<li><span class="who">유양희<small>기획</small></span><span>전화 상담 완료. 견적서 작성 예정.</span><span class="date">12-12 11:30</span></li>
\t\t<li><span class="who">시스템<small>자동</small></span><span>접수 확인 알림톡 발송 (010-1111-2222)</span><span class="date">12-12 10:05</span></li>
\t</ul>
\t<form class="comment-write" data-demo><textarea placeholder="상담 메모"></textarea><button type="submit" class="btn-navy">등록</button></form>
'''
side = box('발송 견적서 <small>버전</small>', table(['버전', '금액', '변동', '발송', '열람', '상태'], [
    [('<b>v3</b>', 'class="l"'), ('4,840,000', 'class="r"'), ('<span class="fc-red">−330,000</span>', 'class="r fs-xs"'), '12-13', badge('열람 2회', 'green'), badge('최신', 'navy')],
    [('v2', 'class="l"'), ('5,170,000', 'class="r"'), ('<span class="fc-main">+770,000</span>', 'class="r fs-xs"'), '12-11', badge('열람 3회', 'green'), badge('대체됨', 'gray')],
    [('v1', 'class="l"'), ('4,400,000', 'class="r"'), '-', '12-09', badge('열람 1회', 'green'), badge('대체됨', 'gray')],
]) + '<div style="padding:10px 16px;display:grid;gap:6px">' + btn('수정 견적서 작성 (v4 · v3 복사)', 'btn-main', 'estimate_form.html') + btn('v3 보기', 'btn-white', '../proposal/index.html') + '</div>', '발송한 버전은 고정(고객이 본 그대로) · 수정은 새 버전으로 · 옛 링크엔 "최신 버전 보기" 안내', nopad=True)
side += box('첨부파일', '<ul style="padding:12px 16px" class="fs-sm"><li><a href="#" class="fc-main"><i class="ti ti-paperclip"></i> 회사소개서.pdf</a> <small class="fc-gray">2.1MB</small></li><li class="mt10"><a href="#" class="fc-main"><i class="ti ti-paperclip"></i> 참고사이트.txt</a> <small class="fc-gray">1KB</small></li></ul>', nopad=True)
side += box('빠른 처리', '<div style="padding:12px 16px;display:grid;gap:6px">' + btn('견적서 작성', 'btn-main', 'estimate_form.html') + btn('프로젝트로 전환', 'btn-navy', 'project_form.html') + btn('회원(고객) 등록', 'btn-white', 'customer_form.html') + btn('상담 안내 발송', 'btn-white', 'notice_send.html') + '</div>', nopad=True)
body = vh + '<form data-demo>\n<div class="grid-side">\n<div>\n' + box('문의 정보', left) + box('상담 이력', cmt) + '</div>\n<div>\n' + side + '</div>\n</div>\n<div class="form-btn">' + btn('목록', 'btn-white', 'inquiry_list.html') + '<button type="submit" class="btn-main">저장</button>' + btn('삭제', 'btn-red-line') + '</div>\n</form>\n'
page('inquiry_view.html', '문의 상세', 'sales', body)

# ---------------- 견적서 ----------------
rows = [
    ['E2026-0088', (f'<a href="estimate_form.html" class="tit">케미코무역 홈페이지 제작</a> ' + badge('v3', 'navy') + '<span class="sub">I2026-0192 · v1 4,400,000 → v2 5,170,000 → v3</span>', 'class="l"'), '케미코무역', ('4,840,000', 'class="r"'), '유양희', '2026-12-13', badge('발송', 'blue'), badge('열람 12-13', 'green'), btn('수정', 'btn-white mini', 'estimate_form.html') + ' ' + btn('PDF', 'btn-white mini')],
    ['E2026-0087', (f'<a href="estimate_form.html" class="tit">덕산종합개발 쇼핑몰 리뉴얼</a><span class="sub">I2026-0191</span>', 'class="l"'), '덕산종합개발', ('7,700,000', 'class="r"'), '유양희', '2026-12-11', badge('발송', 'blue'), badge('열람 12-12', 'green'), btn('수정', 'btn-white mini', 'estimate_form.html') + ' ' + btn('PDF', 'btn-white mini')],
    ['E2026-0086', (f'<a href="estimate_form.html" class="tit">니즈앤 3종 사이트</a><span class="sub">P2026-0012 (제안에서 전환)</span>', 'class="l"'), '니즈앤', ('18,700,000', 'class="r"'), '유양희', '2026-12-07', badge('발송', 'blue'), badge('미열람', 'orange'), btn('수정', 'btn-white mini', 'estimate_form.html') + ' ' + btn('PDF', 'btn-white mini')],
    ['E2026-0085', (f'<a href="estimate_form.html" class="tit">한빛교육그룹 홈페이지</a><span class="sub">I2026-0188</span>', 'class="l"'), '한빛교육그룹', ('8,800,000', 'class="r"'), '유양희', '2026-12-08', badge('계약', 'green'), badge('열람 12-08', 'green'), btn('보기', 'btn-white mini', 'estimate_form.html') + ' ' + btn('PDF', 'btn-white mini')],
]
inner = search_bar([['상태 전체', '작성중', '발송', '열람', '계약', '취소'], ['담당 전체', '유양희', '김기태']], '업체명, 제목') + list_info(88) + table(['번호', '제목 / 연결 문의', '업체', '금액(VAT 포함)', '담당', '작성일', '상태', '열람', '관리'], rows, check=True) + list_btn(btn('선택삭제', 'btn-red-line small'), btn('견적서 작성', 'btn-main small', 'estimate_form.html')) + paging()
page('estimate_list.html', '발송 견적서', 'sales', box('발송 견적서', inner, '문의에 연결된 견적·제안서 — 간단 견적서와 상세 제안서는 같은 문서(섹션 구성만 다름) · 링크 발송·열람 기록·PDF · 계약 시 금액이 프로젝트로 이관'), actions=btn('견적서 작성', 'btn-main', 'estimate_form.html'))

items = '''\t<table class="list-table">
\t\t<thead><tr><th style="width:40px">#</th><th>항목</th><th>내용</th><th style="width:80px">수량</th><th style="width:120px">단가</th><th style="width:120px">금액</th><th style="width:50px"></th></tr></thead>
\t\t<tbody>
'''
for i, (n, c, q, p) in enumerate([('기획', '사이트맵·메뉴구조·원고 정리', 1, '500,000'), ('디자인', '메인 1 + 서브 템플릿 5종', 1, '1,500,000'), ('퍼블리싱', '반응형 코딩 15페이지', 1, '1,200,000'), ('프로그램', '게시판 4개 · 문의폼 · 관리자', 1, '1,000,000'), ('호스팅·도메인', '1년 (디딤 1G + .co.kr)', 1, '200,000')], 1):
    items += f'\t\t<tr><td data-th="#">{i}</td><td data-th="항목">{inp("", n)}</td><td data-th="내용">{inp("", c)}</td><td data-th="수량">{inp("", str(q), ph="", cls="")}</td><td data-th="단가">{inp("", p)}</td><td data-th="금액" class="r"><b>{p}</b></td><td>{btn("×", "btn-red-line mini")}</td></tr>\n'
items += '''\t\t</tbody>
\t</table>
\t<div class="list-btn"><div class="left">''' + btn('+ 항목 추가', 'btn-white small') + sel(['템플릿 불러오기', '홈페이지 기본', '쇼핑몰 기본', 'ERP 기본', '유지보수'], 'md') + '''</div><div class="right"><span class="fs-sm">공급가 <b>4,400,000</b> · VAT <b>440,000</b> · 합계 <b class="fc-main" style="font-size:16px">4,840,000원</b></span></div></div>
'''
# estimate_form.html 은 gen_admin_7 의 build_doc_form('estimate') 로 생성 (제안서와 같은 문서 엔진)

# ---------------- 제안관리 : 아웃바운드 (접점 없는 업체에 메일·전화로 제안) ----------------
pst = {'발굴': 'gray', '제안 발송': 'blue', '회신': 'navy', '미팅': 'orange', '견적 전환': 'green', '보류': 'red'}
prow = [
    ('P2026-0015', '니즈앤', '콘텐츠 유통', 'neez.n', '메일', '2026-12-07', '회신', '12-07 메일 회신 → 3종 사이트 요청', '12-14 견적 발송', '유양희'),
    ('P2026-0014', '(주)한결물류', '물류', 'hangyul.co.kr', '전화', '2026-12-05', '제안 발송', '대표 통화, 리뉴얼 관심 있음', '12-16 재통화', '김기태'),
    ('P2026-0013', '서울치과네트워크', '병원', 'seouldent.kr', '메일', '2026-12-03', '발굴', '구사이트 2019년 제작 (비반응형)', '12-15 메일 발송', '김기태'),
    ('P2026-0012', '대한금속', '제조', 'daehanmetal.co.kr', '메일', '2026-11-28', '미팅', '12-10 방문 미팅 완료', '제안서 보완 후 재발송', '유양희'),
    ('P2026-0011', '그린에너지텍', '태양광', 'greenet.kr', '전화', '2026-11-20', '보류', '내년 예산 확정 후 연락 요청', '2027-02 재접촉', '김기태'),
]
rows = [[pick(r[6], list(pst.items())), r[0], (f'<a href="proposal_form.html" class="tit">{r[1]}</a><span class="sub">{r[3]}</span>', 'class="l"'), r[2], badge(r[4], 'line'), r[5], (r[7], 'class="l"'), (r[8], 'class="l"'), r[9], (btn('견적문의로', 'btn-navy mini', 'inquiry_view.html') if r[6] in ('회신', '미팅') else btn('이력', 'btn-white mini', 'proposal_form.html'))] for r in prow]
inner = search_bar([['상태 전체'] + list(pst), ['채널 전체', '메일', '전화', '방문', '소개'], ['업종 전체', '제조', '병원', '물류', '교육', '콘텐츠 유통'], ['담당 전체', '유양희', '김기태']], '업체명, 사이트, 메모')
inner += list_info(42, '이달 발송 <b>11</b>건 · 회신 <b>3</b>건 · 견적 전환 <b>1</b>건')
inner += table(['상태', '번호', '업체명 / 사이트', '업종', '채널', '최근 접촉', '최근 메모', '다음 액션', '담당', '관리'], rows, check=True)
inner += list_btn(btn('선택삭제', 'btn-red-line small') + btn('선택 → 타겟 그룹 저장', 'btn-white small'), btn('타겟 업체 등록', 'btn-main small', 'proposal_form.html'))
inner += paging()
page('proposal_list.html', '타겟 업체', 'sales', stats([('발굴 업체', '42', '곳'), ('이달 제안 발송', '11', '건'), ('회신', '3', '건'), ('견적 전환', '1', '건', True)]) + box('타겟 업체 목록', inner, '접점 없는 업체를 발굴해 등록 → 업체에 맞춘 제안서(HTML) 발송 → 회신 오면 「견적문의로」 전환 · 타겟 그룹으로 묶으면 홍보 일괄 발송'), actions=btn('제안 업체 등록', 'btn-main', 'proposal_form.html'))

# 제안 업체 등록·상세
pbasic = form_table([
    ('업체명', inp('', '니즈앤', 'md'), '업종', sel(['콘텐츠 유통', '제조', '병원', '물류', '교육', '기타'])),
    ('현재 사이트', inp('', 'neez.n', 'md'), '사이트 상태', sel(['비반응형(구형)', '없음', '반응형', '쇼핑몰', '모름'])),
    ('대표자', inp('', '', 'sm'), '담당자', inp('', '', 'sm')),
    ('전화', inp('', '02-000-0000', 'sm'), '이메일', inp('', 'info@neezn.com', 'md')),
    ('주소', inp('', '', 'lg')),
    ('발굴 경로', sel(['검색', '소개', '전시회', '구 고객', '기타']), '담당', sel(['유양희', '김기태'])),
    ('상태', sel(list(pst)), '다음 액션', '<div class="inline">' + inp(typ='date', cls='sm', val='2026-12-14') + inp('', '견적 발송', 'md') + '</div>'),
    ('제안 포인트', '<textarea style="height:80px">글로벌 콘텐츠 세일즈 사이트 + 굿즈 카탈로그 + 커머스 3종 — 현 사이트 영문 미지원, 모바일 깨짐</textarea>'),
], col2=True)
plog = '''\t<ul class="comment-list">
\t\t<li><span class="who">유양희<small>메일</small></span><span>회신 — 3종 사이트 견적 요청. 굿즈 시안 먼저 보고 싶다고 함.</span><span class="date">12-07 15:20</span></li>
\t\t<li><span class="who">유양희<small>메일</small></span><span>제안서(PDF) 발송 — 포트폴리오 5건 첨부</span><span class="date">12-02 10:00</span></li>
\t\t<li><span class="who">유양희<small>전화</small></span><span>대표 부재, 담당자 메일 확보</span><span class="date">11-28 14:10</span></li>
\t</ul>
\t<form class="comment-write" data-demo>''' + sel(['메일', '전화', '방문', '기타'], 'sm') + '''<textarea placeholder="접촉 내용"></textarea><button type="submit" class="btn-navy">등록</button></form>
'''
pside = box('제안서', '<div style="padding:12px 16px;display:grid;gap:6px">' + btn('이 업체용 제안서 작성', 'btn-main', 'proposal_doc_form.html') + '</div>' + table(['번호', '발송', '수신', '조회', '문의', ''], [['PR2026-0031', '-', badge('임시저장', 'gray'), '-', '-', btn('수정', 'btn-white mini', 'proposal_doc_form.html')], ['PR2026-0022', '12-02', badge('수신완료', 'green'), '5', '1', btn('리포트', 'btn-navy mini', 'proposal_report.html')]]), 'DB 내용으로 HTML 제안서 생성 → 링크 발송 → 열람 시 수신 기록', nopad=True)
pside += box('빠른 처리', '<div style="padding:12px 16px;display:grid;gap:6px">' + btn('견적으로 전환', 'btn-navy', 'inquiry_view.html') + btn('회원(고객) 등록', 'btn-white', 'customer_form.html') + '</div>', nopad=True)
body = '<form data-demo>\n<div class="grid-side">\n<div>\n' + box('업체 정보', pbasic) + box('접촉 이력', plog) + '</div>\n<div>\n' + pside + '</div>\n</div>\n<div class="form-btn">' + btn('목록', 'btn-white', 'proposal_list.html') + '<button type="submit" class="btn-main">저장</button>' + btn('삭제', 'btn-red-line') + '</div>\n</form>\n'
page('proposal_form.html', '타겟 상세', 'sales', body)

# ---------------- AS·수정요청 ----------------
AS_ST = [('신규', 'red'), ('작업중', 'blue'), ('고객확인', 'orange'), ('완료', 'green'), ('보류', 'gray')]
rows = [
    [pick('신규', AS_ST), 'R2026-0412', '2026-12-13', (f'<a href="as_view.html" class="tit">ABC산업</a><span class="sub">abc-ind.co.kr</span>', 'class="l"'), '김민수', badge('텍스트', 'line'), ('메인 회사소개 문구 변경', 'class="l"'), '-', ('오늘', 'class="fc-red fw-b"'), badge('정액', 'green'), btn('처리', 'btn-navy mini', 'as_view.html')],
    [pick('작업중', AS_ST), 'R2026-0411', '2026-12-12', (f'<a href="as_view.html" class="tit">대한학원</a><span class="sub">abc-academy.co.kr</span>', 'class="l"'), '박OO', badge('장애', 'red'), ('게시판 첨부파일 오류', 'class="l"'), '김기태', ('D-1', 'class="fc-red fw-b"'), badge('정액', 'green'), btn('처리', 'btn-navy mini', 'as_view.html')],
    [pick('작업중', AS_ST), 'R2026-0410', '2026-12-11', (f'<a href="as_view.html" class="tit">케미코무역</a><span class="sub">chemiko.co.kr</span>', 'class="l"'), '한OO', badge('이미지', 'line'), ('메인 배너 교체 (3종)', 'class="l"'), '김기태', 'D-3', badge('건별 50,000', 'navy'), btn('처리', 'btn-navy mini', 'as_view.html')],
    [pick('고객확인', AS_ST), 'R2026-0409', '2026-12-10', (f'<a href="as_view.html" class="tit">넥스필</a><span class="sub">nexfil.co.kr</span>', 'class="l"'), '송OO', badge('기능', 'navy'), ('제품페이지 추가 (유료)', 'class="l"'), '묵', '-', badge('건별 150,000', 'navy'), btn('처리', 'btn-navy mini', 'as_view.html')],
    [pick('완료', AS_ST), 'R2026-0408', '2026-12-08', (f'<a href="as_view.html" class="tit">새하늘병원</a><span class="sub">saehaneul.kr</span>', 'class="l"'), '이OO', badge('텍스트', 'line'), ('진료시간 변경', 'class="l"'), '김기태', '-', badge('정액', 'green'), btn('보기', 'btn-white mini', 'as_view.html')],
    [pick('완료', AS_ST), 'R2026-0407', '2026-12-05', (f'<a href="as_view.html" class="tit">소망스터드용접</a><span class="sub">smstud.com</span>', 'class="l"'), '강OO', badge('장애', 'red'), ('SSL 인증서 경고', 'class="l"'), '묵', '-', badge('무료', 'gray'), btn('보기', 'btn-white mini', 'as_view.html')],
]
inner = search_bar([['상태 전체', '신규', '작업중', '고객확인', '완료', '보류'], ['유형 전체', '텍스트', '이미지', '기능', '장애', '기타'], ['접수 전체', '마이페이지', '전화', '카톡', '직원 등록'], ['담당 전체', '김기태', '묵', '유양희', '미배정'], ['과금 전체', '정액(계약)', '건별 과금', '무료 처리']], '업체명, 도메인, 제목')
inner += list_info(412, '신규 <b class="fc-red">3</b> · 작업중 <b>4</b> · 고객확인 <b>2</b>')
inner += table(['상태', '번호', '접수일', '업체 / 사이트', '요청자', '유형', '제목', '담당', '기한', '과금', '관리'], rows, check=True)
inner += list_btn(btn('선택 담당 배정', 'btn-white small', attrs='data-pop="#pop-assign"') + btn('선택 완료 처리', 'btn-white small'), btn('요청 안내 링크 발송', 'btn-navy small', attrs='data-pop="#pop-aslink"') + btn('요청 직접 등록', 'btn-main small', 'as_form.html'))
inner += paging()
body = stats([('신규 요청', '3', '건', True), ('작업중', '4', '건'), ('고객 확인 대기', '2', '건'), ('이달 완료', '38', '건')]) + box('AS·수정요청 목록', inner, '전화·카톡으로 오면 「요청 안내 링크」를 카톡·SMS로 보내 마이페이지 폼 접수로 유도')
page('as_list.html', '건별 요청 (AS·수정)', 'maintenance', body, actions=btn('안내 링크 발송', 'btn-navy', attrs='data-pop="#pop-aslink"') + btn('요청 등록', 'btn-main', 'as_form.html'), extra_pop=popup('pop-aslink', '요청 안내 링크 발송', form_table([('고객', '<div class="inline">' + inp('', '', 'md', '업체명·연락처 검색') + btn('검색', 'btn-navy small') + '</div>'), ('수신', inp('', '010-4444-5555', 'sm')), ('채널', '<div class="chk-group"><label><input type="radio" name="ch" checked> 알림톡</label><label><input type="radio" name="ch"> SMS</label></div>'), ('템플릿', sel(['수정요청 접수 안내 (마이페이지 링크)', '장애 접수 안내'], 'lg')), ('미리보기', '<textarea readonly style="height:90px">[이지워크] 안녕하세요 대한학원님, 요청하신 수정 사항은 아래 링크에서 접수해 주시면 담당자가 바로 확인합니다.\nhttps://my.easywork.kr/r/aB3kZ</textarea>')]), size='sm') + popup('pop-assign', '담당자 배정', form_table([('담당자', sel(['김기태', '묵', '유양희'], 'md')), ('기한', inp(typ='date', cls='sm')), ('알림', '<div class="chk-group"><label><input type="checkbox" checked> 담당자 알림</label><label><input type="checkbox"> 고객 접수 안내</label></div>')]), size='sm'))

vh = '''\t<div class="box">
\t\t<div class="view-head">
\t\t\t<div class="inline mb10">''' + badge('작업중', 'blue') + badge('장애', 'red') + '''<span class="fc-gray fs-xs">R2026-0411 · 접수 2026-12-12 09:40 · 고객 마이페이지</span></div>
\t\t\t<h3>게시판 첨부파일 오류</h3>
\t\t\t<div class="meta"><span><b>고객</b> 대한학원 (박OO · 010-4444-5555)</span><span><b>사이트</b> <a href="#" class="fc-main">abc-academy.co.kr</a></span><span><b>담당</b> 김기태</span><span><b>기한</b> <span class="fc-red">2026-12-14 (D-1)</span></span><span><b>유지보수</b> 정액 계약중 (~2027-06-30)</span></div>
\t\t</div>
\t\t<div class="box-body">''' + steps(['접수', '담당 배정', '작업중', '고객 확인', '완료'], 2) + '''</div>
\t</div>
'''
content = '''\t<div class="view-content">
\t\t<p>공지사항 게시판에서 hwp 파일을 첨부하면 "파일 업로드에 실패했습니다" 메시지가 나옵니다.<br>어제까지는 잘 됐는데 오늘부터 안 되네요. 5MB 정도 파일입니다.</p>
\t\t<p class="mt10"><img src="../assets/img/user.svg" alt="" style="width:80px;border:1px solid #ddd"></p>
\t</div>
\t<div class="view-file"><b>첨부</b> <a href="#"><i class="ti ti-photo"></i> 오류화면.png</a><a href="#"><i class="ti ti-file"></i> 테스트파일.hwp</a></div>
'''
proc = form_table([
    ('상태', '<div class="inline">' + sel(['신규', '담당 배정', '작업중', '고객 확인', '완료', '보류'], 'sm') + sel(['담당 김기태', '묵', '유양희'], 'sm') + inp(typ='date', cls='sm', val='2026-12-14') + '</div>'),
    ('과금', '<div class="chk-group"><label><input type="radio" name="pay" checked> 정액 계약 (포함)</label><label><input type="radio" name="pay"> 건별 과금</label><label><input type="radio" name="pay"> 무료 처리</label></div><div class="inline mt10">' + sel(['단가표 선택', '텍스트 수정 30,000', '이미지·배너 교체 50,000', '페이지 추가 150,000', '직접 입력'], 'md') + inp('', '0', 'sm') + '<span>원</span>' + inp('', '', 'md', '무료 사유 (예: 소개 고객, 단순 오타)') + '</div>'),
    ('처리 내용', '<textarea>업로드 용량 제한(2MB) → 10MB로 상향. php.ini upload_max_filesize 수정 완료. 고객 확인 요청 예정.</textarea>'),
    ('고객 알림', '<div class="chk-group"><label><input type="checkbox" checked> 마이페이지</label><label><input type="checkbox" checked> 알림톡</label><label><input type="checkbox"> 이메일</label></div>'),
])
cmt = '''\t<ul class="comment-list">
\t\t<li><span class="who">김기태<small>담당</small></span><span>서버 설정 확인 중입니다. 오늘 중 처리하겠습니다.</span><span class="date">12-12 10:20</span></li>
\t\t<li><span class="who">박OO<small>고객</small></span><span>급합니다. 내일 공지 올려야 해요.</span><span class="date">12-12 09:55</span></li>
\t</ul>
\t<form class="comment-write" data-demo><textarea placeholder="코멘트 (고객 공개 여부 선택)"></textarea><div><button type="submit" class="btn-navy block">등록</button><label class="fs-xs mt10 inline"><input type="checkbox" checked> 고객 공개</label></div></form>
'''
side = box('고객·사이트 정보', form_table([('고객', '<a href="customer_view.html" class="fc-main">대한학원</a>'), ('프로젝트', '<a href="project_view.html" class="fc-main">P2025-0142 학원 홈페이지</a>'), ('호스팅', '디딤 2번 · PHP 7.4'), ('유지보수', badge('정액 계약', 'green') + ' ~2027-06-30'), ('이달 요청', '3건 (정액 2 · 무료 1)'), ('건별 미수금', '0원')]))
side += box('견적·명세서', '<div style="padding:12px 16px;display:grid;gap:6px">' + btn('건별 작업 견적서 발송', 'btn-navy', 'service_estimate_form.html') + btn('거래명세서', 'btn-white', 'service_estimate_form.html') + '</div>' + table(['일시', '문서', '금액', '상태'], [['12-05', badge('견적서', 'gray'), '165,000', badge('열람', 'green')]]), nopad=True)
side += box('같은 고객 요청 이력', table(['일자', '제목', '상태'], [['12-01', ('팝업 교체', 'class="l"'), badge('완료', 'green')], ['11-15', ('메인 문구', 'class="l"'), badge('완료', 'green')]]))
body = vh + '<form data-demo>\n<div class="grid-side">\n<div>\n' + box('요청 내용', content) + box('처리', proc) + box('코멘트', cmt) + '</div>\n<div>\n' + side + '</div>\n</div>\n<div class="form-btn">' + btn('목록', 'btn-white', 'as_list.html') + '<button type="submit" class="btn-main">저장</button><button type="submit" class="btn-green">완료 처리</button></div>\n</form>\n'
page('as_view.html', '요청 상세', 'maintenance', body)

body = '<form data-demo>\n' + box('요청 등록', form_table([
    ('고객<span class="req">*</span>', '<div class="inline">' + inp('', '', 'md', '고객 검색') + btn('검색', 'btn-navy small') + '</div>'),
    ('프로젝트·사이트', sel(['고객 선택 후 표시'], 'md')),
    ('접수 경로', sel(['전화', '카톡', '이메일', '직접 방문'], 'sm') + '<span class="help">마이페이지 폼으로 들어온 요청은 자동 등록 — 직원이 대신 등록할 때만 사용</span>'),
    ('유형', sel(['텍스트 수정', '이미지 수정', '기능 수정', '장애', '기타'], 'sm')),
    ('제목<span class="req">*</span>', inp('', '', 'lg')),
    ('내용', '<textarea></textarea>'),
    ('첨부', '<div class="filebox"><input type="text" class="upload-name" readonly><label class="btn-white" for="f2">파일 선택</label><input type="file" id="f2" multiple></div>'),
    ('담당 / 기한', '<div class="inline">' + sel(['미배정', '김기태', '묵', '유양희']) + inp(typ='date', cls='sm') + '</div>'),
    ('과금', '<div class="chk-group"><label><input type="radio" name="pay" checked> 정액 계약 (포함)</label><label><input type="radio" name="pay"> 건별 과금</label><label><input type="radio" name="pay"> 무료 처리</label></div>'),
])) + '<div class="form-btn">' + btn('목록', 'btn-white', 'as_list.html') + '<button type="submit" class="btn-main">등록</button></div>\n</form>\n'
page('as_form.html', '요청 등록', 'maintenance', body)

# ---------------- 유지보수 ----------------
rows = [
    [(f'<a href="maintenance_view.html" class="tit">국립예술단체연합회</a><span class="sub">nafa.or.kr</span>', 'class="l"'), '최OO', '010-1212-3434', badge('연 정액', 'navy'), '2026-01-01 ~ 2026-12-31', ('D-18', 'class="fc-orange fw-b"'), ('2,400,000', 'class="r"'), '12건', badge('계약진행', 'blue'), btn('견적', 'btn-navy mini', 'service_estimate_form.html') + ' ' + btn('갱신', 'btn-navy mini')],
    [(f'<a href="maintenance_view.html" class="tit">대한학원</a><span class="sub">abc-academy.co.kr</span>', 'class="l"'), '박OO', '010-4444-5555', badge('월 정액', 'blue'), '2026-07-01 ~ 2027-06-30', 'D-199', ('100,000/월', 'class="r"'), '3건', badge('이용중', 'green'), btn('견적', 'btn-navy mini', 'service_estimate_form.html')],
    [(f'<a href="maintenance_view.html" class="tit">새하늘병원</a><span class="sub">saehaneul.kr</span>', 'class="l"'), '이OO', '010-6666-7777', badge('연 정액', 'navy'), '2026-03-01 ~ 2027-02-28', 'D-77', ('1,200,000', 'class="r"'), '8건', badge('이용중', 'green'), btn('견적', 'btn-navy mini', 'service_estimate_form.html')],
    [(f'<a href="maintenance_view.html" class="tit">넥스필</a><span class="sub">nexfil.co.kr</span>', 'class="l"'), '송OO', '010-8888-9999', badge('건별', 'gray'), '-', '-', ('건별', 'class="r"'), '2건', badge('건별', 'gray'), btn('견적', 'btn-navy mini', 'service_estimate_form.html')],
    [(f'<a href="maintenance_view.html" class="tit">케미코무역</a><span class="sub">chemiko.co.kr</span>', 'class="l"'), '한OO', '010-1111-2222', badge('연 정액', 'navy'), '2025-12-01 ~ 2026-11-30', ('만료', 'class="fc-red fw-b"'), ('900,000', 'class="r"'), '15건', badge('만료', 'red'), btn('견적', 'btn-navy mini', 'service_estimate_form.html') + ' ' + btn('갱신', 'btn-navy mini')],
]
inner = search_bar([['구분 전체', '월 정액', '연 정액', '건별', '없음'], ['상태 전체', '이용중', '만료 임박(30일)', '만료', '계약진행'], ['담당 전체', '김기태', '묵']], '업체명, 도메인, 담당자') + list_info(86, '만료 임박 <b class="fc-red">4</b> · 만료 <b>2</b>') + table(['업체 / 사이트', '고객명', '휴대전화', '구분', '기간', '잔여', '금액', '요청 건수', '상태', '관리'], rows, check=True) + list_btn(btn('선택 만료 안내 발송', 'btn-white small'), '') + paging()
body = stats([('유지보수 계약', '86', '건', True), ('월 정액', '31', '건'), ('연 정액', '42', '건'), ('만료 임박 30일', '4', '건')]) + box('정액 계약 목록', inner, '월·연 정액 계약 — 등록은 프로젝트 > 유지보수 탭 · 건별 요청은 옆 탭')
page('maintenance_list.html', '정액 유지보수 계약', 'maintenance', body)

# ---------------- 정액 계약 상세 ----------------
m_info = form_table([
    ('업체', '<b class="fs-lg">국립예술단체연합회</b> <a href="https://nafa.or.kr" target="_blank" class="fs-sm fc-main"><i class="ti ti-external-link"></i> nafa.or.kr</a> <span class="fc-gray fs-xs ml10">M2026-0012 · 프로젝트 <a href="project_view.html" class="fc-main">P2024-0003</a></span>', '기능', btn('수정', 'btn-navy mini', 'maintenance_form.html') + ' ' + btn('갱신 등록', 'btn-white mini') + ' ' + btn('목록', 'btn-white mini', 'maintenance_list.html')),
    ('구분', badge('연 정액', 'navy') + ' 연간 유지보수', '상태', badge('계약진행', 'blue') + ' <span class="fc-orange fw-b">D-18</span>'),
    ('계약 기간', '2026-01-01 ~ 2026-12-31', '계약 금액', '2,400,000 <span class="fc-gray fs-xs">(VAT 포함 · 월 200,000)</span>'),
    ('고객', '<a href="customer_view.html" class="fc-main">최OO</a> · 010-1212-3434 · choi@nafa.or.kr', '담당', '김기태'),
    ('포함 범위', '텍스트·이미지 수정 월 5건 · 게시판 관리 · 보안 업데이트 · 장애 대응 (영업일 1일)', '제외', '신규 페이지 제작 · 기능 개발 · 디자인 리뉴얼 (건별 견적)'),
    ('청구', '2026-01-05 세금계산서 발행 · ' + badge('입금 01-12', 'green'), '다음 갱신', '2027-01-01 ~ 2027-12-31 · 갱신 안내 ' + badge('발송 12-01', 'green')),
    ('메모', '2027년부터 PHP 8.5 전환 포함 · 연간 계약 조건으로 협의 중', '고객 공개', '<div class="chk-group"><label><input type="checkbox" checked> 마이페이지에 계약·잔여 건수 표시</label></div>'),
], col2=True)
m_req = table(['접수일', '번호', '유형', '제목', '담당', '상태', '과금'], [
    ['12-10', 'R2026-0405', badge('텍스트', 'line'), ('공연일정 12월 업데이트', 'class="l"'), '김기태', badge('완료', 'green'), '정액 포함'],
    ['11-28', 'R2026-0398', badge('장애', 'red'), ('달력 게시판 오류', 'class="l"'), '묵', badge('완료', 'green'), '정액 포함'],
    ['11-15', 'R2026-0391', badge('기능', 'navy'), ('공연일정 아이캘린더 내보내기', 'class="l"'), '묵', badge('완료', 'green'), '건별 330,000'],
    ['10-20', 'R2026-0377', badge('이미지', 'line'), ('메인 배너 교체', 'class="l"'), '김기태', badge('완료', 'green'), '정액 포함'],
]) + list_btn('<span class="fs-xs fc-gray">이번 계약 기간 12건 · 정액 포함 10 · 건별 2</span>', btn('요청 등록', 'btn-main small', 'as_form.html'))
m_bill = table(['일자', '구분', '내용', '금액', '상태'], [
    ['2026-01-05', badge('세금계산서', 'navy'), ('2026 연간 유지보수', 'class="l"'), ('2,400,000', 'class="r"'), badge('입금', 'green')],
    ['2026-11-20', badge('세금계산서', 'navy'), ('아이캘린더 내보내기 (건별)', 'class="l"'), ('330,000', 'class="r"'), badge('입금', 'green')],
]) + list_btn('', btn('청구', 'btn-white small', 'billing_form.html') + btn('견적서', 'btn-navy small', 'service_estimate_form.html'))
m_hist = table(['기간', '구분', '금액', '상태'], [
    ['2026-01-01 ~ 2026-12-31', '연 정액', ('2,400,000', 'class="r"'), badge('진행중', 'blue')],
    ['2025-01-01 ~ 2025-12-31', '연 정액', ('2,200,000', 'class="r"'), badge('종료', 'gray')],
    ['2024-05-01 ~ 2024-12-31', '월 정액', ('150,000/월', 'class="r"'), badge('종료', 'gray')],
])
m_cmt = '''\t<ul class="comment-list">
\t\t<li class="cus"><span class="who">최OO<small>고객 · 마이페이지</small></span><span>내년 계약도 같은 조건으로 진행 부탁드립니다.</span><span class="date">12-10 11:20</span></li>
\t\t<li><span class="who">김기태<small>담당 · 공개</small></span><span>2027 갱신 견적서 보내드렸습니다. PHP 8.5 전환 포함입니다.</span><span class="date">12-01 15:00</span></li>
\t\t<li class="sys"><span class="who">시스템<small>안내</small></span><span>만료 30일 전 갱신 안내 알림톡 발송 (010-1212-3434)</span><span class="date">12-01 09:00</span></li>
\t</ul>
\t<form class="comment-write" data-demo></form>
'''
body = tabs([('m-info', '기본정보', m_info), ('m-req', '요청 이력 (12)', m_req), ('m-bill', '청구·입금', m_bill), ('m-hist', '갱신 이력', m_hist), ('m-cmt', '코멘트 (3)', m_cmt)])
page('maintenance_view.html', '정액 계약 상세', 'maintenance', body)
page('maintenance_expire.html', '만료 예정', 'maintenance', box('만료 예정 (60일)', table(['업체 / 사이트', '구분', '만료일', '잔여', '금액', '안내 발송', '상태', ''], [
    [('국립예술단체연합회<span class="sub">nafa.or.kr</span>', 'class="l"'), '연 정액', '2026-12-31', ('D-18', 'class="fc-orange fw-b"'), '2,400,000', '30일 전 ' + badge('발송', 'green'), badge('계약진행', 'blue'), btn('갱신 등록', 'btn-navy mini')],
    [('케미코무역<span class="sub">chemiko.co.kr</span>', 'class="l"'), '연 정액', '2026-11-30', ('만료 13일', 'class="fc-red fw-b"'), '900,000', '7일 전 ' + badge('발송', 'green'), badge('만료', 'red'), btn('갱신 등록', 'btn-navy mini')],
    [('위매드<span class="sub">wemadenter.com</span>', 'class="l"'), '연 정액', '2027-01-31', 'D-49', '1,200,000', badge('미발송', 'gray'), badge('이용중', 'green'), btn('안내 발송', 'btn-white mini')],
], check=True) + list_btn(btn('선택 안내 발송', 'btn-navy small'), '')))

# ---------------- 호스팅 / 도메인 ----------------
rows = []
for d in [
    ('한빛교육그룹', 'hanbit.co.kr', '박지영', '010-1234-5678', '디딤 2번', '1G', '2026-12-01 ~ 2027-11-30', 352, '165,000', 'green', '이용중'),
    ('케미코무역', 'chemiko.co.kr', '한OO', '010-1111-2222', '디딤 2번', '1G', '2025-12-26 ~ 2026-12-25', 12, '165,000', 'orange', '만료임박'),
    ('대한학원', 'abc-academy.co.kr', '박OO', '010-4444-5555', '카페24', '비즈니스', '2026-03-01 ~ 2027-02-28', 77, '198,000', 'green', '이용중'),
    ('소망스터드용접', 'smstud.com', '강OO', '010-3131-3232', '디딤 2번', '500M', '2026-10-30 ~ 2027-10-29', 320, '110,000', 'green', '이용중'),
    ('새하늘병원', 'saehaneul.kr', '이OO', '010-6666-7777', '디딤 2번', '3G', '2026-01-10 ~ 2027-01-09', 27, '330,000', 'orange', '만료임박'),
    ('빅하우스', 'teumtada.com', '조OO', '010-5151-5252', '카페24', '프리미엄', '2026-06-01 ~ 2027-05-31', 169, '396,000', 'green', '이용중'),
    ('엠지코리아', 'mgkorea.kr', '문OO', '010-7171-7272', '고객 자체', '-', '-', 0, '-', 'gray', '자체'),
]:
    rem = f'<b class="fc-red">D-{d[7]}</b>' if 0 < d[7] <= 30 else (f'D-{d[7]}' if d[7] else '-')
    cost = {'1G': '60,000', '500M': '40,000', '3G': '120,000', '비즈니스': '99,000', '프리미엄': '198,000'}.get(d[5], '-')
    rows.append([(f'<a href="hosting_view.html" class="tit">{d[0]}</a>', 'class="l"'), (f'<a href="https://{d[1]}" target="_blank" class="fc-main">{d[1]}</a>', 'class="l"'), d[2], d[3], d[4], d[5], d[6], rem, (d[8], 'class="r"'), (cost, 'class="r fc-gray"'), badge(d[10], d[9]), btn('견적', 'btn-navy mini', 'service_estimate_form.html') + ' ' + btn('FTP', 'btn-white mini', attrs='data-pop="#pop-ftp"')])
inner = search_bar([['서버 전체', '디딤 1번', '디딤 2번', '카페24', '고객 자체'], ['상태 전체', '이용중', '만료임박(30일)', '만료', '해지'], ['용량 전체', '500M', '1G', '3G', '5G 이상']], '업체명, 도메인, 고객명') + list_info(312, '만료 임박 <b class="fc-red">11</b> · 이달 갱신 매출 <b>2,145,000</b>') + table(['업체명', '웹사이트', '고객명', '휴대전화', '서버', '용량', '기간', '잔여', '판매가(원/년)', '원가', '상태', '관리'], rows, check=True) + list_btn(btn('선택 만료 안내 발송', 'btn-navy small', 'hosting_notice.html') + btn('선택 기간 연장', 'btn-white small', attrs='data-pop="#pop-extend"'), '') + paging()
ftp = popup('pop-ftp', '접속 정보 · 한빛교육그룹 (hanbit.co.kr)', '<form data-demo>' + form_table([
    ('서버', sel(['디딤 2번', '디딤 1번', '카페24', '고객 자체'], 'sm') + inp('', '/home/hanbit/public_html', 'md', '경로')),
    ('FTP', '<div class="inline">' + inp('', 'ftp.hanbit.co.kr', 'md') + inp('', '21', 'sm', '포트') + inp('', 'hanbit', 'sm', '아이디') + inp('', '••••••••', 'sm', '비밀번호') + btn('복사', 'btn-white mini') + '</div>'),
    ('DB', '<div class="inline">' + inp('', 'localhost', 'sm') + inp('', 'hanbit_db', 'sm', 'DB명') + inp('', 'hanbit', 'sm', '아이디') + inp('', '••••••••', 'sm', '비밀번호') + btn('복사', 'btn-white mini') + '</div>'),
    ('관리자', '<div class="inline">' + inp('', 'https://hanbit.co.kr/admin', 'md') + inp('', 'admin', 'sm', '아이디') + inp('', '••••••••', 'sm', '비밀번호') + btn('열기', 'btn-white mini') + '</div>'),
    ('PHP / 솔루션', '<div class="inline">' + sel(['7.4', '8.1', '8.3'], 'sm') + sel(['그누보드5', '영카트5', '이지워크', '워드프레스', '기타'], 'sm') + '</div>'),
    ('메모', inp('', 'SSH 불가, 파일매니저로 업로드', 'lg')),
    ('열람 권한', '<div class="chk-group"><label><input type="checkbox" checked> 비밀번호는 권한 있는 직원만 표시 · 열람 시 로그 기록</label></div>'),
]) + '</form>', foot='<button type="button" class="btn-main">저장</button><button type="button" class="btn-white" data-pop-close>닫기</button>', size='md')
ext = popup('pop-extend', '기간 일괄 연장', form_table([('선택', '2건 (케미코무역, 새하늘병원)'), ('연장 기간', sel(['1년', '2년', '3년', '6개월'], 'sm')), ('입금 확인', '<div class="chk-group"><label><input type="checkbox"> 입금 확인됨 (장부 연결)</label></div>'), ('계산서', '<div class="chk-group"><label><input type="checkbox" checked> 연장 후 세금계산서 자동 생성</label></div>')]), size='sm')
body = stats([('호스팅 고객', '312', '개사', True), ('디딤 2번', '198', ''), ('카페24', '96', ''), ('만료 임박 30일', '11', '건')]) + box('호스팅 목록', inner, '등록·수정은 프로젝트 > 호스팅 탭 · 원가는 서버 탭의 서버별 단가에서 자동')
page('hosting_list.html', '호스팅', 'hosting', body, extra_pop=ftp + ext)

# ---------------- 서버 (서버별 사이트 인벤토리) ----------------
srows = [
    [(f'<a href="#" class="tit">디딤 1번</a><span class="sub">didim1 · 211.xx.xx.11</span>', 'class="l"'), badge('웹호스팅', 'line'), '디딤365', ('48', 'class="r"'), ('210,000', 'class="r"'), '월', '구 서버 잔여 사이트 — 2번으로 이전 중', badge('정리중', 'orange'), btn('사이트', 'btn-white mini', 'hosting_list.html') + ' ' + btn('접속', 'btn-white mini', attrs='data-pop="#pop-server"')],
    [(f'<a href="#" class="tit">디딤 2번</a><span class="sub">didim2 · 211.xx.xx.22</span>', 'class="l"'), badge('웹호스팅', 'line'), '디딤365', ('198', 'class="r"'), ('330,000', 'class="r"'), '월', 'PHP 7.4 / 8.1 · 메인 서버', badge('운영', 'green'), btn('사이트', 'btn-white mini', 'hosting_list.html') + ' ' + btn('접속', 'btn-white mini', attrs='data-pop="#pop-server"')],
    [(f'<a href="#" class="tit">카페24</a><span class="sub">cafe24 · 개별 계정</span>', 'class="l"'), badge('계정형', 'line'), '카페24', ('96', 'class="r"'), ('사이트별', 'class="r"'), '년', '사이트마다 별도 계정 · 원가는 호스팅 건별 입력', badge('운영', 'green'), btn('사이트', 'btn-white mini', 'hosting_list.html') + ' ' + btn('접속', 'btn-white mini', attrs='data-pop="#pop-server"')],
    [(f'<a href="#" class="tit">고객 자체</a><span class="sub">AWS · 가비아 등 고객 서버</span>', 'class="l"'), badge('외부', 'gray'), '-', ('14', 'class="r"'), ('-', 'class="r"'), '-', '접속 정보만 보관', badge('외부', 'gray'), btn('사이트', 'btn-white mini', 'hosting_list.html')],
]
inner = table(['서버', '종류', '제공사', '사이트 수', '원가', '단위', '메모', '상태', '관리'], srows) + list_btn(btn('+ 서버 추가', 'btn-white small', attrs='data-pop="#pop-server"'), '<span class="fs-xs fc-gray">원가 합계 월 <b>540,000</b> · 호스팅 판매 합계 월환산 <b>4,120,000</b></span>')
site_rows = [
    [('hanbit.co.kr', 'class="l"'), ('한빛교육그룹', 'class="l"'), 'hanbit', '/home/hanbit', '7.4', '그누보드5', '1G', '2027-11-30', badge('이용중', 'green'), btn('FTP', 'btn-white mini', attrs='data-pop="#pop-ftp"')],
    [('chemiko.co.kr', 'class="l"'), ('케미코무역', 'class="l"'), 'chemiko', '/home/chemiko', '8.1', '그누보드5', '1G', '2026-12-25', badge('만료임박', 'orange'), btn('FTP', 'btn-white mini', attrs='data-pop="#pop-ftp"')],
    [('smstud.com', 'class="l"'), ('소망스터드용접', 'class="l"'), 'smstud', '/home/smstud', '8.1', '그누보드5', '500M', '2027-10-29', badge('이용중', 'green'), btn('FTP', 'btn-white mini', attrs='data-pop="#pop-ftp"')],
    [('saehaneul.kr', 'class="l"'), ('새하늘병원', 'class="l"'), 'saehaneul', '/home/saehaneul', '7.4', '그누보드5', '3G', '2027-01-09', badge('만료임박', 'orange'), btn('FTP', 'btn-white mini', attrs='data-pop="#pop-ftp"')],
]
sites = search_bar([['디딤 2번', '디딤 1번', '카페24', '고객 자체'], ['PHP 전체', '7.4', '8.1', '8.3'], ['솔루션 전체', '그누보드5', '영카트5', '이지워크', '기타']], '도메인, 업체명, 계정') + list_info(198) + table(['도메인', '업체명', '계정', '경로', 'PHP', '솔루션', '용량', '만료', '상태', '접속'], site_rows, check=True) + list_btn(btn('선택 서버 이전 기록', 'btn-white small'), '') + paging()
spop = popup('pop-server', '서버 등록·접속 정보', '<form data-demo>' + form_table([
    ('서버명', inp('', '디딤 2번', 'md'), '코드', inp('', 'didim2', 'sm')),
    ('종류', sel(['웹호스팅(공용)', '계정형', '가상서버', '외부']), '제공사', inp('', '디딤365', 'sm')),
    ('IP / 호스트', inp('', '211.xx.xx.22', 'md'), '원가', '<div class="inline">' + inp('', '330,000', 'sm') + sel(['월', '년'], 'sm') + '</div>'),
    ('관리 콘솔', '<div class="inline">' + inp('', 'https://my.didim365.com', 'md') + inp('', 'easywork', 'sm', '아이디') + inp('', '••••••••', 'sm', '비밀번호') + '</div>'),
    ('루트 / SSH', '<div class="inline">' + inp('', 'root@211.xx.xx.22', 'md') + inp('', '22', 'sm', '포트') + inp('', '••••••••', 'sm', '비밀번호') + '</div>'),
    ('계약 기간', '<div class="inline">' + inp(typ='date', cls='sm', val='2026-01-01') + '<span>~</span>' + inp(typ='date', cls='sm', val='2026-12-31') + '</div>', '상태', sel(['운영', '정리중', '해지'])),
    ('메모', '<textarea style="height:60px">PHP 7.4 / 8.1 선택 가능. 백업은 매일 03:00 자동.</textarea>'),
], col2=True) + '</form>', size='md')
body = stats([('서버', '3', '대', True), ('수용 사이트', '342', '개'), ('서버 원가', '540,000', '원/월'), ('PHP 7.4 잔여', '61', '개')]) + box('서버 목록', inner, '어느 서버에 어느 사이트가 있는지 — 서버 원가 합계와 호스팅 판매 합계 비교') + box('디딤 2번 · 수용 사이트', sites, '서버 클릭 시 해당 서버 사이트만 표시')
page('server_list.html', '서버 설정', 'hosting', body, extra_pop=spop + ftp)

rows = []
for d in [
    ('hanbit.co.kr', '한빛교육그룹', '가비아', '2026-12-01 ~ 2027-11-30', 352, '22,000', 'green', '이용중'),
    ('hanbit.com', '한빛교육그룹', '가비아', '2026-12-01 ~ 2027-11-30', 352, '16,500', 'green', '이용중'),
    ('abc-academy.co.kr', '대한학원', '후이즈', '2025-12-20 ~ 2026-12-20', 7, '22,000', 'red', '만료임박'),
    ('chemiko.co.kr', '케미코무역', '가비아', '2025-12-26 ~ 2026-12-25', 12, '22,000', 'orange', '만료임박'),
    ('smstud.com', '소망스터드용접', '고객 자체', '-', 0, '-', 'gray', '자체'),
    ('teumtada.com', '빅하우스', '카페24', '2026-06-01 ~ 2027-05-31', 169, '16,500', 'green', '이용중'),
]:
    rem = f'<b class="fc-red">D-{d[4]}</b>' if 0 < d[4] <= 30 else (f'D-{d[4]}' if d[4] else '-')
    own = badge('고객 명의', 'line') if d[2] == '고객 자체' or d[0] in ('teumtada.com',) else badge('이지워크 대행', 'navy')
    rows.append([(f'<a href="domain_view.html" class="tit">{d[0]}</a>', 'class="l"'), (f'<a href="project_view.html">{d[1]}</a>', 'class="l"'), d[2], own, d[3], rem, (d[5], 'class="r"'), badge(d[7], d[6]), btn('whois', 'btn-white mini') + ' ' + btn('견적', 'btn-navy mini', 'service_estimate_form.html')])
inner = search_bar([['기관 전체', '가비아', '후이즈', '카페24', '고객 자체'], ['명의 전체', '이지워크 대행', '고객 명의'], ['상태 전체', '이용중', '만료임박', '만료', '자체관리'], ['확장자 전체', '.co.kr', '.kr', '.com', '.net', '.org']], '도메인, 업체명') + list_info(421, '만료 임박 <b class="fc-red">6</b>') + table(['도메인', '업체명', '등록기관', '명의', '기간', '잔여', '판매가(원/년)', '상태', '관리'], rows, check=True) + list_btn(btn('선택 만료 안내 발송', 'btn-navy small', 'hosting_notice.html') + btn('whois 일괄 조회', 'btn-white small'), '') + paging()
page('domain_list.html', '도메인', 'hosting', stats([('관리 도메인', '421', '개', True), ('가비아', '280', ''), ('후이즈', '72', ''), ('만료 임박 30일', '6', '건')]) + box('도메인 목록', inner, '이지워크 대행 = 우리가 갱신·과금 / 고객 명의 = 만료 안내만 (whois로 만료일 자동 검증)'))

body = box('만료 안내 발송', form_table([
    ('대상', '<div class="chk-group"><label><input type="checkbox" checked> 호스팅</label><label><input type="checkbox" checked> 도메인</label><label><input type="checkbox" checked> SSL</label><label><input type="checkbox"> 유지보수</label></div>'),
    ('만료 기준', '<div class="inline">' + sel(['30일 이내', '15일 이내', '7일 이내', '이미 만료'], 'sm') + '<span>→ 업체 <b class="fc-main">11</b>곳 · 항목 <b class="fc-main">17</b>건</span></div>'),
    ('묶음', '<div class="chk-group"><label><input type="checkbox" checked> 같은 업체의 호스팅·도메인·SSL은 한 통으로 묶어 발송 (항목별 금액 + 합계)</label></div>'),
    ('템플릿', sel(['이용기간 만료 안내 (기본)', '만료 임박 2차 안내', '만료 후 안내'], 'md')),
    ('채널', '<div class="chk-group"><label><input type="checkbox" checked> 이메일</label><label><input type="checkbox" checked> 알림톡</label><label><input type="checkbox"> SMS (알림톡 실패 시)</label></div>'),
    ('미리보기', '<div class="notice-box">[이지워크] #{업체명} 고객님, 아래 서비스 이용기간이 곧 종료됩니다.<br>#{항목표 : 호스팅 디딤 2번 1G · 2026-12-25 · 165,000원 / 도메인 chemiko.co.kr · 2026-12-25 · 22,000원}<br>합계 #{합계}원 (VAT 포함) · 연장을 원하시면 국민은행 000-000-000000 (주)이지워크 로 입금해 주세요. 상세: #{마이페이지 링크}</div>'),
]), nopad=False)
def _items(lst):
    return '<ul class="item-list">' + ''.join(f'<li>{badge(k, c)}<span>{v}</span></li>' for k, c, v in lst) + '</ul>'
body += box('발송 대상 (업체 단위)', table(['업체명', '포함 항목', '가장 빠른 만료', '잔여', '합계', '이메일', '휴대전화', '최근 발송'], [
    [('대한학원', 'class="l"'), (_items([('도메인', 'blue', 'abc-academy.co.kr · 12-20 · 22,000')]), 'class="l"'), '2026-12-20', ('D-7', 'class="fc-red fw-b"'), ('22,000', 'class="r"'), 'park@abc.com', '010-4444-5555', '12-06 (30일 전)'],
    [('케미코무역', 'class="l"'), (_items([('호스팅', 'navy', '디딤 2번 1G · 12-25 · 165,000'), ('도메인', 'blue', 'chemiko.co.kr · 12-25 · 22,000'), ('SSL', 'line', 'chemiko.co.kr DV · 12-25 · 110,000')]), 'class="l"'), '2026-12-25', ('D-12', 'class="fc-orange fw-b"'), ('297,000', 'class="r"'), 'chemiko@naver.com', '010-1111-2222', '-'],
    [('새하늘병원', 'class="l"'), (_items([('호스팅', 'navy', '디딤 2번 3G · 01-09 · 330,000'), ('도메인', 'blue', 'saehaneul.kr · 01-09 · 22,000')]), 'class="l"'), '2027-01-09', 'D-27', ('352,000', 'class="r"'), 'info@saehaneul.kr', '010-6666-7777', '-'],
    [('위매드', 'class="l"'), (_items([('호스팅', 'navy', '카페24 비즈니스 · 01-15 · 198,000')]), 'class="l"'), '2027-01-15', 'D-33', ('198,000', 'class="r"'), 'wemad@wemadenter.com', '010-9999-0000', '-'],
], check=True) + list_btn('<span class="fs-xs fc-gray">업체 1곳 = 안내 1통 · 항목이 여러 개면 표로 묶여 나감 · 발송 결과는 각 항목의 "최근 발송"에 기록</span>', btn('선택 발송', 'btn-main small')))
page('hosting_notice.html', '만료 안내 발송', 'hosting', body)

# ---------------- SSL / 앱 ----------------
rows = [
    [(f'<a href="ssl_view.html" class="tit">소망스터드용접</a>', 'class="l"'), (f'<a href="#" class="fc-main">smstud.com</a>', 'class="l"'), '강OO', 'Sectigo DV', '2025-12-28 ~ 2026-12-28', ('D-15', 'class="fc-orange fw-b"'), ('110,000', 'class="r"'), badge('만료임박', 'orange'), btn('갱신', 'btn-navy mini')],
    [(f'<a href="ssl_view.html" class="tit">한빛교육그룹</a>', 'class="l"'), (f'<a href="#" class="fc-main">hanbit.co.kr</a>', 'class="l"'), '박지영', "Let's Encrypt", '자동 갱신', '-', ('0', 'class="r"'), badge('이용중', 'green'), ''],
    [(f'<a href="ssl_view.html" class="tit">새하늘병원</a>', 'class="l"'), (f'<a href="#" class="fc-main">saehaneul.kr</a>', 'class="l"'), '이OO', 'Sectigo OV', '2026-03-01 ~ 2027-02-28', 'D-77', ('220,000', 'class="r"'), badge('이용중', 'green'), btn('견적', 'btn-navy mini', 'service_estimate_form.html')],
    [(f'<a href="ssl_view.html" class="tit">빅하우스</a>', 'class="l"'), (f'<a href="#" class="fc-main">teumtada.com</a>', 'class="l"'), '조OO', '카페24 SSL', '2026-06-01 ~ 2027-05-31', 'D-169', ('99,000', 'class="r"'), badge('이용중', 'green'), btn('견적', 'btn-navy mini', 'service_estimate_form.html')],
]
inner = search_bar([['종류 전체', "Let's Encrypt", 'Sectigo DV', 'Sectigo OV', '카페24 SSL'], ['상태 전체', '이용중', '만료임박', '만료']], '업체명, 도메인') + list_info(164) + table(['업체명', '도메인', '고객명', '인증서', '기간', '잔여', '금액(원/년)', '상태', '관리'], rows, check=True) + list_btn(btn('선택 안내 발송', 'btn-navy small'), '') + paging()
ssl_auto = popup('pop-ssl-auto', 'SSL 자동 발급 · chemiko.co.kr (유서트 DV 1년)', '<form data-demo>' + steps(['CSR 생성', '유서트 신청', '도메인 검증', '발급·다운로드', '서버 설치', '완료'], 2) + form_table([
    ('대상', '<div class="inline">' + inp('', 'chemiko.co.kr', 'md') + '<div class="chk-group"><label><input type="checkbox" checked> www 포함</label></div>' + sel(['유서트 DV 1년 (110,000)', '유서트 DV 2년', '유서트 OV 1년', '와일드카드', "Let's Encrypt (무료·90일 자동)"], 'md') + '</div>'),
    ('1. CSR · 개인키', '<span class="dot-st"></span>생성 완료 (RSA 2048 · CN=chemiko.co.kr) · 개인키 암호화 저장 ' + btn('CSR 보기', 'btn-white mini')),
    ('2. 유서트 신청', '<span class="dot-st"></span>주문번호 UC-2026-88213 · 12-13 14:10 · 파트너 API'),
    ('3. 도메인 검증', '<div class="chk-group"><label><input type="radio" name="dv" checked> HTTP 파일 — 프로젝트 FTP(디딤 2번 · /home/chemiko)에 <code>.well-known/pki-validation/…txt</code> 자동 업로드</label><label><input type="radio" name="dv"> DNS TXT — 도메인이 이지워크 대행이면 자동, 고객 명의면 안내 발송</label><label><input type="radio" name="dv"> 이메일 (admin@도메인)</label></div><span class="dot-st" style="margin-top:8px"></span><span class="fs-sm">검증 파일 업로드 완료 · 인증기관 확인 대기 (보통 5~30분) ' + btn('지금 확인', 'btn-white mini') + '</span>'),
    ('4. 발급·다운로드', '<span class="dot-st off"></span>대기 — 발급되면 crt·체인·pfx 자동 저장 (서류함)'),
    ('5. 서버 설치', '<div class="chk-group"><label><input type="radio" name="ins" checked> 디딤 공용호스팅 — 관리콘솔 업로드 (수동 · 체크리스트 안내)</label><label><input type="radio" name="ins"> 루트 서버 — SSH로 자동 설치 + 웹서버 재시작</label><label><input type="radio" name="ins"> 카페24 — 수동</label><label><input type="radio" name="ins"> 고객 자체 서버 — 파일만 전달</label></div>'),
    ('6. 완료 처리', '<div class="chk-group"><label><input type="checkbox" checked> SSL 목록 만료일 갱신 (2027-12-13)</label><label><input type="checkbox" checked> 만료 30일 전 자동 재발급</label><label><input type="checkbox" checked> 고객 알림톡 (설치 완료)</label><label><input type="checkbox" checked> 장부 청구와 연결 (B2026-0189)</label></div>'),
]) + '</form>', foot='<button type="button" class="btn-white" data-pop-close>닫기</button><button type="button" class="btn-white">중단</button><button type="button" class="btn-main">다음 단계 실행</button>', size='md')
page('ssl_list.html', 'SSL', 'hosting', stats([('SSL 관리', '164', '건', True), ('유료 인증서', '58', '건'), ('무료(LE)', '106', '건'), ('만료 임박', '3', '건')]) + box('SSL 인증서 목록', inner, '유료는 유서트 파트너 API로 신청~발급 자동 · 도메인 검증은 프로젝트 FTP로 파일 자동 업로드 · 설치는 서버 종류별'), actions=btn('자동 발급', 'btn-main', attrs='data-pop="#pop-ssl-auto"'), extra_pop=ssl_auto)
rows = [
    [(f'<a href="app_view.html" class="tit">빅하우스 (틈타다)</a>', 'class="l"'), 'teumtada.com', '조OO', '010-5151-5252', '웹뷰 앱 · 안드로이드+iOS', '2026-06-01 ~ 2027-05-31', 'D-169', ('660,000', 'class="r"'), badge('이용중', 'green'), btn('견적', 'btn-navy mini', 'service_estimate_form.html')],
    [(f'<a href="app_view.html" class="tit">뷰티닥터</a>', 'class="l"'), 'beautydoctor.kr', '권OO', '010-9191-9292', '웹뷰 앱 · 안드로이드', '2026-09-01 ~ 2027-08-31', 'D-261', ('440,000', 'class="r"'), badge('이용중', 'green'), btn('견적', 'btn-navy mini', 'service_estimate_form.html')],
]
page('app_list.html', '앱', 'hosting', box('앱 목록', search_bar([['종류 전체', '웹뷰 앱', '하이브리드', '네이티브']], '업체명, 도메인') + list_info(7) + table(['업체명', '웹사이트', '고객명', '휴대전화', '구분', '기간', '잔여', '금액', '상태', '관리'], rows, check=True)))

# ---------------- 서비스 상세 (호스팅 / 도메인 / SSL / 앱) : 같은 틀, 기본정보만 다름 ----------------
def svc_view(fn, title, head_rows, extra_tabs=(), ext_hist=None, notice=None, pop=''):
    info = form_table(head_rows, col2=True)
    hist = table(['기간', '구분', '금액', '계산서', '입금', '처리'], ext_hist or [
        ['2026-12-01 ~ 2027-11-30', '연장 (1년)', ('165,000', 'class="r"'), badge('발행 11-25', 'green'), badge('입금 11-28', 'green'), '김기태'],
        ['2025-12-01 ~ 2026-11-30', '연장 (1년)', ('150,000', 'class="r"'), badge('발행', 'green'), badge('입금', 'green'), '김기태'],
        ['2024-12-01 ~ 2025-11-30', '신규', ('150,000', 'class="r"'), badge('발행', 'green'), badge('입금', 'green'), '유양희'],
    ]) + list_btn('', btn('연장 등록', 'btn-navy small') + btn('견적서', 'btn-white small', 'service_estimate_form.html') + btn('청구', 'btn-white small', 'billing_form.html'))
    ntc = table(['일시', '구분', '채널', '수신', '내용', '결과'], notice or [
        ['2026-11-01 09:00', badge('만료 30일', 'navy'), '알림톡 · 메일', '010-1234-5678', ('이용기간 만료 안내 (호스팅+도메인 묶음)', 'class="l"'), badge('열람', 'green')],
        ['2026-11-28 14:10', badge('입금 확인', 'green'), '알림톡', '010-1234-5678', ('입금 확인 · 연장 완료 안내', 'class="l"'), badge('전송', 'green')],
        ['2025-11-01 09:00', badge('만료 30일', 'navy'), '알림톡 · 메일', '010-1234-5678', ('이용기간 만료 안내', 'class="l"'), badge('열람', 'green')],
    ]) + list_btn('', btn('안내 발송', 'btn-white small', 'hosting_notice.html'))
    cmt = '''\t<ul class="comment-list">
\t\t<li><span class="who">김기태<small>담당 · 비공개</small></span><span>내년 연장 시 2G로 업그레이드 제안 예정 (용량 85% 사용 중)</span><span class="date">12-10 11:20</span></li>
\t\t<li class="sys"><span class="who">시스템<small>안내</small></span><span>입금 확인 · 기간 연장 처리 (2027-11-30)</span><span class="date">11-28 14:10</span></li>
\t</ul>
\t<form class="comment-write" data-demo></form>
'''
    body = tabs([('s-info', '기본정보', info)] + list(extra_tabs) + [('s-hist', '연장·청구 이력', hist), ('s-ntc', '안내 발송 이력', ntc), ('s-cmt', '코멘트 (2)', cmt)])
    page(fn, title, 'hosting', body, extra_pop=pop)

_fn = lambda edit, lst: btn('수정', 'btn-navy mini', edit) + ' ' + btn('목록', 'btn-white mini', lst)
_co = '<b class="fs-lg">한빛교육그룹</b> <a href="https://hanbit.co.kr" target="_blank" class="fs-sm fc-main"><i class="ti ti-external-link"></i> hanbit.co.kr</a> <span class="fc-gray fs-xs ml10">프로젝트 <a href="project_view.html" class="fc-main">P2026-0031</a></span>'
_cus = '<a href="customer_view.html" class="fc-main">박지영</a> · 010-1234-5678 · pjy@hanbit.co.kr'
_pub = '<div class="chk-group"><label><input type="checkbox" checked> 마이페이지에 기간·만료일 표시</label></div>'

svc_view('hosting_view.html', '호스팅 상세', [
    ('업체', _co, '기능', _fn('project_form.html', 'hosting_list.html') + ' ' + btn('FTP·DB', 'btn-white mini', attrs='data-pop="#pop-ftp"')),
    ('상품', badge('호스팅', 'navy') + ' 이지워크 호스팅 1G', '상태', badge('이용중', 'green') + ' D-352'),
    ('서버', '디딤 2번 · /home/hanbit · PHP 8.1 · 그누보드5', '사용량', '디스크 850MB / 1G (85%) · 트래픽 3.2GB/월'),
    ('기간', '2026-12-01 ~ 2027-11-30 (1년)', '금액', '165,000 /년 <span class="fc-gray fs-xs">(기본가 132,000 · 계약가)</span> · 원가 60,000'),
    ('고객', _cus, '담당', '김기태'),
    ('자동 안내', '만료 30일 전 · 7일 전 알림톡+메일 · 만료 후 7일 정지 안내', '묶음', '도메인 hanbit.co.kr · SSL (LE) 과 같은 날 만료 → 한 통으로'),
    ('메모', '백업 매일 03:00 · 2027 연장 시 2G 업그레이드 제안', '고객 공개', _pub),
], extra_tabs=[('s-site', '사이트 정보', form_table([
    ('FTP', 'ftp.hanbit.co.kr : 21 · hanbit · ' + btn('비밀번호 보기', 'btn-white mini') + ' <span class="fc-gray fs-xs">열람 로그 기록</span>'),
    ('DB', 'localhost · hanbit_db · hanbit · ' + btn('비밀번호 보기', 'btn-white mini')),
    ('관리자', '<a href="https://hanbit.co.kr/admin" target="_blank" class="fc-main">hanbit.co.kr/admin</a> · admin · ' + btn('비밀번호 보기', 'btn-white mini')),
    ('솔루션', '그누보드 5.6 · PHP 8.1 · MariaDB 10.6'),
    ('백업', '매일 03:00 · 최근 2026-12-23 · 보관 7일 · ' + btn('백업 다운로드', 'btn-white mini')),
]))], pop=ftp)

svc_view('domain_view.html', '도메인 상세', [
    ('도메인', '<b class="fs-lg">hanbit.co.kr</b> <span class="fc-gray fs-xs ml10">업체 <a href="hosting_view.html" class="fc-main">한빛교육그룹</a> · 프로젝트 <a href="project_view.html" class="fc-main">P2026-0031</a></span>', '기능', _fn('project_form.html', 'domain_list.html') + ' ' + btn('whois', 'btn-white mini')),
    ('등록기관', '가비아 · 이지워크 파트너 계정', '명의', badge('이지워크 대행', 'navy') + ' <span class="fc-gray fs-xs">만료·갱신·과금 우리가 처리</span>'),
    ('기간', '2026-12-01 ~ 2027-11-30 (1년)', '상태', badge('이용중', 'green') + ' D-352'),
    ('금액', '22,000 /년 · 원가 13,500', '네임서버', 'ns.didim.co.kr · ns2.didim.co.kr'),
    ('DNS', 'A 1.2.3.4 · MX mail.hanbit.co.kr · TXT (SPF) ' + btn('DNS 편집', 'btn-white mini'), '연결', '호스팅 <a href="hosting_view.html" class="fc-main">디딤 2번 1G</a> · SSL <a href="ssl_view.html" class="fc-main">Let\'s Encrypt</a>'),
    ('고객', _cus, '담당', '김기태'),
    ('자동 안내', '만료 30일 전 · 7일 전 · 만료 당일 (도메인은 유예 없이 끊기므로 강조)', '고객 공개', _pub),
], ext_hist=[
    ['2026-12-01 ~ 2027-11-30', '연장 (1년)', ('22,000', 'class="r"'), badge('발행 11-25', 'green'), badge('입금 11-28', 'green'), '김기태'],
    ['2025-12-01 ~ 2026-11-30', '연장 (1년)', ('22,000', 'class="r"'), badge('발행', 'green'), badge('입금', 'green'), '김기태'],
    ['2021-02-01 ~ 2025-11-30', '이전 등록 (고객 → 이지워크 대행)', ('-', 'class="r"'), '-', '-', '유양희'],
])

svc_view('ssl_view.html', 'SSL 상세', [
    ('인증서', '<b class="fs-lg">chemiko.co.kr</b> <span class="fc-gray fs-xs ml10">업체 <a href="hosting_view.html" class="fc-main">케미코무역</a> · 프로젝트 <a href="project_view.html" class="fc-main">P2026-0022</a></span>', '기능', _fn('project_form.html', 'ssl_list.html') + ' ' + btn('재발급', 'btn-white mini', attrs='data-pop="#pop-ssl-auto"')),
    ('종류', '유서트 DV 1년 · www 포함', '상태', badge('이용중', 'green') + ' D-355'),
    ('기간', '2026-12-13 ~ 2027-12-13', '금액', '110,000 /년 · 원가 55,000'),
    ('발급', '주문 UC-2026-88213 · 12-13 14:10 · 파트너 API · 검증 HTTP 파일', '설치', '디딤 2번 공용호스팅 · 관리콘솔 업로드 · 12-13 15:20 김기태'),
    ('파일', 'chemiko.crt · chain.crt · chemiko.pfx (서류함) ' + btn('다운로드', 'btn-white mini'), '자동 갱신', '<div class="chk-group"><label><input type="checkbox" checked> 만료 30일 전 자동 재발급 → 설치 체크리스트 알림</label></div>'),
    ('고객', '<a href="customer_view.html" class="fc-main">한OO</a> · 010-1111-2222', '담당', '김기태'),
    ('메모', '-', '고객 공개', _pub),
], ext_hist=[
    ['2026-12-13 ~ 2027-12-13', '신규 발급', ('110,000', 'class="r"'), badge('발행 12-13', 'green'), badge('입금 12-15', 'green'), '김기태'],
], pop=ssl_auto)

svc_view('app_view.html', '앱 상세', [
    ('앱', '<b class="fs-lg">틈타다</b> <span class="fc-gray fs-xs ml10">업체 <a href="hosting_view.html" class="fc-main">빅하우스</a> · teumtada.com · 프로젝트 <a href="project_view.html" class="fc-main">P2025-0040</a></span>', '기능', _fn('project_form.html', 'app_list.html')),
    ('구분', '웹뷰 앱 · 안드로이드 + iOS', '상태', badge('이용중', 'green') + ' D-169'),
    ('기간', '2026-06-01 ~ 2027-05-31 (1년)', '금액', '660,000 /년 <span class="fc-gray fs-xs">(개발자 계정·심사·OS 대응 포함)</span>'),
    ('스토어', '구글 플레이 <a href="#" class="fc-main">com.teumtada.app</a> v2.3.1 (12-01) · 앱스토어 <a href="#" class="fc-main">id1234567890</a> v2.3.1 (12-03)', '계정', '구글 개발자 계정 이지워크 · 애플 개발자 계정 고객 명의 (연 129,000 고객 직접 결제)'),
    ('푸시', 'FCM · 월 발송 1,200건', '최근 심사', '2026-12-03 iOS 승인 · 2026-11-20 iOS 반려 (스크린샷) → 수정 후 재심사'),
    ('고객', '<a href="customer_view.html" class="fc-main">조OO</a> · 010-5151-5252', '담당', '묵'),
    ('메모', '2027-03 애플 개발자 계정 갱신 고객 안내 필요', '고객 공개', _pub),
], ext_hist=[
    ['2026-06-01 ~ 2027-05-31', '연장 (1년)', ('660,000', 'class="r"'), badge('발행 05-25', 'green'), badge('입금 05-30', 'green'), '묵'],
    ['2025-06-01 ~ 2026-05-31', '신규 (개발 포함)', ('3,300,000', 'class="r"'), badge('발행', 'green'), badge('입금', 'green'), '묵'],
], notice=[
    ['2026-05-01 09:00', badge('만료 30일', 'navy'), '알림톡 · 메일', '010-5151-5252', ('앱 관리 이용기간 만료 안내', 'class="l"'), badge('열람', 'green')],
    ['2026-11-20 16:00', badge('심사', 'orange'), '알림톡', '010-5151-5252', ('iOS 심사 반려 · 스크린샷 교체 후 재심사 안내', 'class="l"'), badge('전송', 'green')],
])

# ---------------- 모듈별 설정 ----------------
def code_table(rows):
    return table(['순서', '코드', '이름', '색상', '사용', ''], [['<div class="inline"><i class="ti ti-grip-vertical fc-gray"></i>' + inp('', str(i), 'sm') + '</div>', inp('', c, 'sm'), inp('', n, 'md'), badge(n, col), '<input type="checkbox" checked>', btn('삭제', 'btn-red-line mini')] for i, (c, n, col) in enumerate(rows, 1)])
PC = [('project_config.html', '진행단계', box('진행단계', code_table([('contract', '계약', 'gray'), ('plan', '기획', 'gray'), ('design', '디자인', 'blue'), ('publish', '퍼블리싱', 'orange'), ('dev', '개발', 'navy'), ('qa', '검수', 'green'), ('done', '완료', 'green'), ('hold', '보류', 'red')]) + list_btn(btn('+ 단계 추가', 'btn-white small'), '<span class="fs-xs fc-gray">순서대로 진행 흐름(스텝)에 표시 · 색상은 목록 배지</span>'), '프로젝트 상세의 스텝 표시 순서')), ('project_config_kind.html', '구분', box('구분', code_table([('web', '홈페이지', 'line'), ('shop', '쇼핑몰', 'line'), ('erp', 'ERP·솔루션', 'line'), ('app', '앱', 'line'), ('maint', '유지보수', 'line'), ('etc', '기타', 'line')]) + list_btn(btn('+ 구분 추가', 'btn-white small'), ''))), ('project_config_label.html', '라벨', box('라벨 (프로젝트명 옆 아이콘)', table(['순서', '코드', '아이콘명', '글자색', '배경색', '이미지', '미리보기', '사용', ''], [['<div class="inline"><i class="ti ti-grip-vertical fc-gray"></i>' + inp('', str(i), 'sm') + '</div>', inp('', c, 'sm'), inp('', n, 'md'), '<div class="inline"><input type="color" value="' + fc + '">' + inp('', fc, 'sm') + '</div>', '<div class="inline"><input type="color" value="' + bg + '">' + inp('', bg, 'sm') + '</div>', '<div class="filebox"><input type="text" class="upload-name" readonly value="' + img + '"><label class="btn-white mini" for="lb-' + c + '">선택</label><input type="file" id="lb-' + c + '"></div>', '<span class="plabel" style="color:' + fc + ';background:' + bg + '">' + n + '</span>', '<input type="checkbox" checked>', btn('삭제', 'btn-red-line mini')] for i, (c, n, fc, bg, img) in enumerate([('sme_growth', '중소성장서비스', '#ffffff', '#1d4ed8', ''), ('voucher', '바우처', '#ffffff', '#15803d', ''), ('gov', '정부지원', '#1e2d3b', '#fde68a', ''), ('urgent', '긴급', '#ffffff', '#dc2626', ''), ('partner', '협력사 외주', '#1e2d3b', '#e5e7eb', 'partner.png')], 1)]) + list_btn(btn('+ 라벨 추가', 'btn-white small'), '<span class="fs-xs fc-gray">이미지를 넣으면 글자 대신 이미지 아이콘 · 프로젝트 등록에서 여러 개 선택 가능 · 목록·상세·마이페이지 프로젝트명 옆에 표시</span>'), '예) 프로젝트명 <span class="plabel" style="color:#fff;background:#1d4ed8">중소성장서비스</span> — 지원사업·구분값을 한눈에')), ('project_config_default.html', '기본값', box('기본값', form_table([('프로젝트 번호 형식', '<div class="inline">' + inp('', 'P{YYYY}-{0000}', 'md') + '<span>→ P2026-0031</span></div>'), ])))]
for _fn, _nm, _b in PC:
    body = '<form data-demo>\n' + _b + '<div class="form-btn"><button type="submit" class="btn-main">저장</button></div>\n</form>\n'
    page(_fn, '프로젝트 설정 · ' + _nm, 'project', body)
body = '<form data-demo>\n' + box('요청 유형', code_table([('text', '텍스트 수정', 'line'), ('image', '이미지 수정', 'line'), ('func', '기능 수정·추가', 'navy'), ('error', '장애', 'red'), ('etc', '기타', 'gray')]) + list_btn(btn('+ 유형 추가', 'btn-white small'), '')) + box('처리 기준', form_table([('기본 처리 기한', '<div class="inline">' + inp('', '3', 'sm') + '<span>영업일 (장애는</span>' + inp('', '1', 'sm') + '<span>영업일)</span></div>'), ('과금 기본값', '<div class="chk-group"><label><input type="radio" name="dp" checked> 정액 계약 고객 → 정액 포함 / 그 외 → 건별 과금</label><label><input type="radio" name="dp"> 항상 직접 선택</label></div>'), ('무료 처리', '<div class="chk-group"><label><input type="checkbox" checked> 무료 처리 시 사유 필수</label><label><input type="checkbox" checked> 건별 과금은 완료 시 장부에 매출 자동 등록</label></div>'), ('안내 링크 유효기간', '<div class="inline">' + inp('', '7', 'sm') + '<span>일 (카톡·SMS로 보낸 마이페이지 접수 링크)</span></div>'), ('자동 배정', '<div class="chk-group"><label><input type="checkbox" checked> 프로젝트 담당자에게 자동 배정</label><label><input type="checkbox"> 미배정 시 관리자 알림</label></div>'), ('고객 알림', '<div class="chk-group"><label><input type="checkbox" checked> 접수</label><label><input type="checkbox" checked> 담당 배정</label><label><input type="checkbox" checked> 처리 완료</label></div>'), ('요청 번호 형식', '<div class="inline">' + inp('', 'R{YYYY}-{0000}', 'md') + '</div>')])) + '<div class="form-btn"><button type="submit" class="btn-main">저장</button></div>\n</form>\n'
page('as_config.html', '유지보수 설정', 'maintenance', body)

# ---------------- 요금표 (상품) ----------------
def price_rows(items):
    return [[inp('', c, 'sm'), inp('', n, 'md'), inp('', sp, 'sm'), '<div class="inline">' + inp('', pr, 'sm') + '<span>원</span></div>', '<div class="inline">' + inp('', '', 'sm', '미입력') + '<span>원</span></div>', u, '<input type="checkbox" checked>', '<input type="checkbox"' + (' checked' if pub else '') + '>', btn('삭제', 'btn-red-line mini')] for c, n, sp, pr, u, pub in items]
hdr = ['코드', '상품명', '사양', '판매가 (VAT 포함)', '원가', '단위', '사용', '고객 노출', '']
body = '<form data-demo>\n' + '<p class="notice-box info mb10">직원 공유 + 마이페이지 "요금 안내"에 같은 표가 보입니다. 계약 시 기본가는 그대로 두고 <b>계약가·할인 사유</b>를 따로 기록합니다 (상품가는 이력이 깨지니 바꾸지 않음).</p>\n'
body += box('웹호스팅', table(hdr, price_rows([('host_1g', '이지워크 호스팅 1G', '디딤 2번 · 1GB', '132,000', '년', True), ('host_2g', '이지워크 호스팅 2G', '디딤 2번 · 2GB', '198,000', '년', True), ('host_3g', '이지워크 호스팅 3G', '디딤 2번 · 3GB', '264,000', '년', True), ('host_5g', '이지워크 호스팅 5G', '디딤 2번 · 5GB', '396,000', '년', True), ('host_10g', '이지워크 호스팅 10G', '디딤 2번 · 10GB', '660,000', '년', True), ('host_c24', '카페24 대행', '카페24 계정 · 실비+관리', '', '년', False), ('host_move', '서버 이전', '사이트·DB 이전 1건 (호스팅만 받을 때 이전비)', '', '건', True)])) + list_btn(btn('+ 상품 추가', 'btn-white small'), '<span class="fs-xs fc-gray">호스팅+도메인 묶음 = 호스팅가 + 22,000 (1G+도메인 154,000 · 2G+도메인 220,000) · 다년 할인은 계약 등록 시 할인율로</span>'))
body += box('도메인', table(hdr, price_rows([('dom_std', '도메인 (.co.kr / .kr / .com / .net)', '등록·관리 포함 · 이지워크 대행 명의', '22,000', '년', True), ('dom_move', '도메인 기관 이전', '타 기관 → 이지워크 관리', '', '건', True)])) + list_btn(btn('+ 상품 추가', 'btn-white small'), ''))
body += box('SSL', table(hdr, price_rows([('ssl_le', 'Let\'s Encrypt', '무료 · 자동 갱신 · 설치비만', '', '건', True), ('ssl_dv', '유료 SSL (DV)', '도메인 인증 · 1년', '', '년', True), ('ssl_wild', '와일드카드', '*.도메인 · 1년', '', '년', False)])) + list_btn(btn('+ 상품 추가', 'btn-white small'), ''))
body += box('앱 · 기타', table(hdr, price_rows([('app_webview', '웹뷰 앱 관리', '안드로이드+iOS · 개발자 계정·심사·OS 대응', '', '년', False), ('mail_host', '메일호스팅', '웹메일 계정', '', '년', False), ('backup', '백업 대행', '매일 자동 백업 · 30일 보관', '', '월', False)])) + list_btn(btn('+ 상품 추가', 'btn-white small'), '<span class="fs-xs fc-gray">종류(호스팅·도메인·SSL·앱·메일·백업)는 코드 목록 — 사용 안 하면 끄기</span>'))
body += '<div class="form-btn"><button type="submit" class="btn-main">저장</button>' + btn('마이페이지 요금 안내 미리보기', 'btn-white', '../client/guide.html') + '</div>\n</form>\n'
page('hosting_price.html', '요금표', 'hosting', body)

body = '<form data-demo>\n' + box('정액 유지보수', table(['코드', '상품명', '포함 범위', '판매가 (VAT 포함)', '단위', '사용', '고객 노출', ''], [[inp('', c, 'sm'), inp('', n, 'md'), inp('', sc, 'lg'), '<div class="inline">' + inp('', pr, 'sm') + '<span>원</span></div>', u, '<input type="checkbox" checked>', '<input type="checkbox" checked>', btn('삭제', 'btn-red-line mini')] for c, n, sc, pr, u, lim in [('mt_basic', '베이직', '텍스트·이미지 수정, 팝업·배너 교체, 장애 우선 대응', '110,000', '월', ''), ('mt_std', '스탠다드', '베이직 + 페이지 추가 + 게시판 설정', '220,000', '월', ''), ('mt_prem', '프리미엄', '스탠다드 + 기능 수정 + 정기 점검', '330,000', '월', ''), ('mt_ent', '엔터프라이즈', '프리미엄 + 전담 담당자 + 월 보고', '550,000', '월', '')]]) + list_btn(btn('+ 상품 추가', 'btn-white small'), '<span class="fs-xs fc-gray">정액은 포함 범위 안내만 — 초과 과금 없음 (요청 건수는 정액 계약 목록에서 확인)</span>'))
body += box('건별 단가 (정액 계약 없는 고객)', table(['코드', '작업', '기준', '단가 (VAT 포함)', '사용', '고객 노출', ''], [[inp('', c, 'sm'), inp('', n, 'md'), inp('', b, 'md'), '<div class="inline">' + inp('', pr, 'sm', '미입력') + '<span>원</span></div>', '<input type="checkbox" checked>', '<input type="checkbox" checked>', btn('삭제', 'btn-red-line mini')] for c, n, b, pr, pt in [('as_text', '텍스트 수정', '페이지당', '', ''), ('as_image', '이미지·배너 교체', '건당', '', ''), ('as_page', '페이지 추가', '1페이지', '', ''), ('as_board', '게시판 추가·설정', '1개', '', ''), ('as_func', '기능 수정·추가', '견적', '0', ''), ('as_seo', '검색등록·기본 SEO 세팅', '1회', '', ''), ('as_edu', '관리자 교육', '시간당', '', ''), ('as_error', '장애 처리 (계약 없음)', '건당', '', '')]]) + list_btn(btn('+ 작업 추가', 'btn-white small'), '<span class="fs-xs fc-gray">"견적"은 단가 0 → 요청 처리 시 금액 직접 입력 · 무료로 해줄 때는 요청에서 「무료 처리」 선택</span>'))
body += '<div class="form-btn"><button type="submit" class="btn-main">저장</button></div>\n</form>\n'
page('maintenance_price.html', '유지보수 요금표', 'maintenance', body)


# ---- 모듈별 설정 (좌측 메뉴 하단 '설정' 그룹) ----
_sw = lambda on=True: '<label class="switch"><input type="checkbox"' + (' checked' if on else '') + '><i></i></label>'
body = '<form data-demo data-autosave>\n' + box('문의 접수', form_table([
    ('문의 구분', '<div class="inline">' + inp('', '홈페이지', 'sm') + inp('', '쇼핑몰', 'sm') + inp('', 'ERP·솔루션', 'sm') + inp('', '앱', 'sm') + inp('', '기타', 'sm') + btn('+ 추가', 'btn-white small') + '</div>'),
    ('유입 경로', '<div class="inline">' + inp('', '홈페이지 폼', 'sm') + inp('', '전화', 'sm') + inp('', '소개', 'sm') + inp('', '네이버', 'sm') + inp('', '정부지원', 'sm') + btn('+ 추가', 'btn-white small') + '</div>'),
    ('예산 구간', '<div class="inline">' + inp('', '100만 이하', 'sm') + inp('', '100~300만', 'sm') + inp('', '300~500만', 'sm') + inp('', '500만 이상', 'sm') + inp('', '미정', 'sm') + '</div>'),
    ('기본 담당자', '<div class="inline">' + sel(['유양희', '김기태', '묵', '순환 배정'], 'sm') + '<span>홈페이지 폼 접수 시 자동 배정</span></div>'),
])) + box('알림', form_table([
    ('접수 알림', '<div class="chk-group"><label><input type="checkbox" checked> 담당자 이메일</label><label><input type="checkbox" checked> 담당자 알림톡</label><label><input type="checkbox"> 대표 알림톡</label></div>'),
    ('고객 자동 회신', '<div class="inline">' + _sw() + sel(['접수 확인 (기본)', '접수 확인 + 담당자 소개'], 'md') + btn('템플릿 편집', 'btn-white small', 'notice_template.html') + '</div>'),
    ('미응답 알림', '<div class="inline"><span>접수 후</span>' + inp('', '24', 'xs') + '<span>시간 안에 상담 기록이 없으면 담당자에게 알림</span></div>'),
])) + box('견적서', form_table([
    ('기본 유효기간', '<div class="inline">' + inp('', '30', 'xs') + '<span>일</span></div>'),
    ('기본 템플릿', '<div class="inline">' + sel(['간단 견적서', '상세 견적서', '회사소개서'], 'md') + btn('템플릿 관리', 'btn-white small', 'proposal_template.html') + '<span>견적서 새로 만들 때 미리 선택되는 템플릿</span></div>'),
    ('종료 처리', '<div class="inline"><span>마지막 상담 후</span>' + inp('', '90', 'xs') + '<span>일 지나면 자동 종료 (목록에서 숨김)</span></div>'),
])) + '</form>\n'
page('inquiry_config.html', '견적 설정', 'sales', body)

body = '<form data-demo data-autosave>\n' + box('서버·호스팅', form_table([
    ('기본 서버', '<div class="inline">' + sel(['디딤 2번', '디딤 1번', '카페24'], 'sm') + '<span>신규 호스팅 등록 시 기본 선택</span></div>'),
    ('기본 용량', sel(['1G', '2G', '3G', '5G', '10G'], 'xs')),
    ('FTP 정보 열람', '<div class="chk-group"><label><input type="radio" name="ftp" checked> 관리자 + 담당자</label><label><input type="radio" name="ftp"> 관리자만</label></div><span class="help">열람 기록은 시스템설정 > 로그에 남습니다</span>'),
])) + box('만료 안내', form_table([
    ('안내 시점', '<div class="chk-group"><label><input type="checkbox" checked> 30일 전</label><label><input type="checkbox" checked> 7일 전</label><label><input type="checkbox" checked> 당일</label><label><input type="checkbox"> 만료 후 7일</label></div>'),
    ('안내 채널', '<div class="chk-group"><label><input type="checkbox" checked> 이메일</label><label><input type="checkbox" checked> 알림톡</label><label><input type="checkbox"> SMS</label></div>'),
    ('템플릿', '<div class="inline">' + sel(['호스팅 만료 안내 (기본)', '도메인 만료 안내', 'SSL 만료 안내'], 'md') + btn('편집', 'btn-white small', 'notice_template.html') + '</div>'),
    ('미납 시 처리', '<div class="inline"><span>만료 후</span>' + inp('', '15', 'xs') + '<span>일 지나면 담당자에게 중지 검토 알림 (자동 중지는 하지 않음)</span></div>'),
])) + box('SSL', form_table([
    ('자동 발급', '<div class="inline">' + _sw() + '<span>유서트 파트너 API 사용 · 키는 시스템설정 > 연동 > SSL</span></div>'),
    ('기본 상품', sel(['DV 1년', 'DV 2년', 'OV 1년'], 'sm')),
])) + '</form>\n'
page('hosting_config.html', '호스팅 설정', 'hosting', body)
