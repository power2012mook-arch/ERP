# -*- coding: utf-8 -*-
"""관리자 1부 : 로그인 / 대시보드 / 프로젝트"""
from gen_common import *

def plabel(n, fc, bg):
    return f' <span class="plabel" style="color:{fc};background:{bg}">{n}</span>'

# ---------------- 로그인 ----------------
login = head('로그인') + '''<div id="login">
	<div class="login-box">
		<h1>EasyWork<span>이지워크 ERP 관리자</span></h1>
		<form class="login-form" data-demo>
			<input type="text" placeholder="아이디" autocomplete="username">
			<input type="password" placeholder="비밀번호" autocomplete="current-password">
			<div class="opt"><label><input type="checkbox"> 아이디 저장</label><a href="#">비밀번호 찾기</a></div>
			<button type="submit" class="btn-navy large block">로그인</button>
		</form>
		<p class="copy">© (주)이지워크 · 직원 전용 시스템입니다.</p>
	</div>
</div>
<script src="../assets/js/ui.js"></script>
</body>
</html>
'''
open(os.path.join(OUT, 'admin', 'login.html'), 'w', encoding='utf-8').write(icons(login))
print('  admin/login.html')

# ---------------- 대시보드 ----------------
body = stats([
    ('진행 프로젝트', '14', '건', True), ('미처리 AS·요청', '7', '건'), ('30일 내 만료', '11', '건'), ('이달 미수금', '4,250,000', '원'),
])
body += stats([
    ('이달 견적문의', '9', '건'), ('이달 매출', '38,600,000', '원'), ('호스팅 고객', '312', '개사'), ('유지보수 계약', '86', '건'),
])
todo = table(['구분', '내용', '기한', '담당', ''], [
    [badge('AS', 'orange'), ('ABC산업 메인 문구 수정', 'class="l"'), ('오늘', 'class="fc-red"'), '김민수', btn('보기', href='as_view.html')],
    [badge('도메인', 'blue'), ('대한학원 abc-academy.co.kr 갱신', 'class="l"'), '12-20', '유양희', btn('보기', href='domain_list.html')],
    [badge('미수', 'red'), ('XYZ병원 잔금 3,300,000원', 'class="l"'), ('16일 경과', 'class="fc-red"'), '유양희', btn('보기', href='books_list.html')],
    [badge('결재', 'navy'), ('한빛교육 2차 시안 승인', 'class="l"'), '12-15', '김기태', btn('보기', href='project_view.html')],
    [badge('SSL', 'gray'), ('소망스터드 인증서 만료', 'class="l"'), '12-28', '묵', btn('보기', href='ssl_list.html')],
])
act = '''\t\t<ul class="timeline" style="padding:16px">
\t\t\t<li><span class="date">13:10</span><span class="dot"><i></i></span><span class="txt"><b>ABC산업 AS 요청 등록</b><small>고객 마이페이지 · 메인 문구 수정</small></span></li>
\t\t\t<li><span class="date">12:30</span><span class="dot"><i></i></span><span class="txt"><b>입금 자동매칭</b><small>3,300,000원 → 프로젝트 #P2026-0023</small></span></li>
\t\t\t<li><span class="date">11:42</span><span class="dot"><i></i></span><span class="txt"><b>호스팅 이용안내 발송</b><small>한빛교육 · 이메일 + 알림톡</small></span></li>
\t\t\t<li><span class="date">10:05</span><span class="dot"><i></i></span><span class="txt"><b>견적문의 접수</b><small>케미코무역 · 홈페이지 리뉴얼</small></span></li>
\t\t\t<li><span class="date">09:30</span><span class="dot"><i></i></span><span class="txt"><b>세금계산서 발행</b><small>새하늘병원 · 1,650,000원</small></span></li>
\t\t</ul>
'''
body += '\t<div class="grid2">\n' + box('오늘 처리할 일', todo, '결재·요청·만료·미수 통합', btn('전체', href='my_work.html')) + box('최근 활동', act, '전 모듈 활동 로그') + '\t</div>\n'
exp = table(['구분', '업체명', '대상', '만료일', '잔여', '금액', '안내'], [
    [badge('도메인', 'blue'), '대한학원', 'abc-academy.co.kr', '2026-12-20', ('D-7', 'class="fc-red fw-b"'), '22,000', badge('발송완료', 'green')],
    [badge('호스팅', 'navy'), '케미코무역', '디딤 2번 · 1G', '2026-12-25', ('D-12', 'class="fc-orange fw-b"'), '165,000', badge('미발송', 'gray')],
    [badge('SSL', 'gray'), '소망스터드', 'smstud.com', '2026-12-28', 'D-15', '110,000', badge('미발송', 'gray')],
    [badge('유지보수', 'orange'), '국립예술단체연합회', '연간 유지보수', '2026-12-31', 'D-18', '2,400,000', badge('계약진행', 'blue')],
])
proj = table(['프로젝트', '단계', '담당', '오픈예정', '진행률'], [
    [('한빛교육그룹 홈페이지' + plabel('중소성장서비스', '#fff', '#1d4ed8'), 'class="l"'), badge('디자인', 'blue'), '김기태', '2027-01-15', '<div class="progress"><i style="width:45%"></i></div>'],
    [('ABC산업 리뉴얼', 'class="l"'), badge('개발', 'navy'), '묵', '2026-12-30', '<div class="progress"><i style="width:70%"></i></div>'],
    [('새하늘병원', 'class="l"'), badge('퍼블리싱', 'orange'), '김기태', '2027-01-08', '<div class="progress"><i style="width:60%"></i></div>'],
    [('호랑이굴 엔터테인먼트', 'class="l"'), badge('기획', 'gray'), '유양희', '2027-02-01', '<div class="progress"><i style="width:15%"></i></div>'],
])
body += '\t<div class="grid2">\n' + box('만료 예정 (30일)', exp, '', btn('만료 안내 발송', 'btn-navy small', 'hosting_notice.html')) + box('진행 프로젝트', proj, '', btn('전체', href='project_list.html')) + '\t</div>\n'
page('index.html', '대시보드', 'dashboard', body, h2_small='2026-12-13 (일) · 김기태님 안녕하세요', actions=btn('빠른 등록', 'btn-main', attrs='data-pop="#pop-quick"'),
     extra_pop=popup('pop-quick', '빠른 등록', '''\t\t\t<div class="fav-list" style="grid-template-columns:repeat(3,1fr)">
\t\t\t\t<a href="project_form.html"><i class="ti ti-folder-plus"></i>프로젝트</a>
\t\t\t\t<a href="inquiry_view.html"><i class="ti ti-mail-opened"></i>견적문의</a>
\t\t\t\t<a href="as_form.html"><i class="ti ti-tools"></i>AS·수정요청</a>
\t\t\t\t<a href="customer_form.html"><i class="ti ti-building"></i>고객</a>
\t\t\t\t<a href="tax_form.html"><i class="ti ti-file-invoice"></i>세금계산서</a>
\t\t\t\t<a href="board_form.html"><i class="ti ti-edit"></i>게시글</a>
\t\t\t</div>
''', foot='<button type="button" class="btn-white" data-pop-close>닫기</button>', size='sm'))

# ---------------- 프로젝트 목록 (행 클릭 → 상세) ----------------
LABELS = {'P2026-0031': plabel('중소성장서비스', '#fff', '#1d4ed8'), 'P2026-0029': plabel('바우처', '#fff', '#15803d'), 'P2026-0027': plabel('정부지원', '#1e2d3b', '#fde68a'), 'P2026-0030': plabel('긴급', '#fff', '#dc2626')}
STAGES = [('계약', 'gray'), ('기획', 'gray'), ('디자인', 'blue'), ('퍼블리싱', 'orange'), ('개발', 'navy'), ('검수', 'green'), ('완료', 'green'), ('보류', 'red')]
SVC_COLS = ['host', 'domain', 'ssl', 'app', 'maint', 'pg', 'sms', 'talk']
SVC = {'web': ('홈페이지', 'navy'), 'domain': ('도메인', 'line'), 'maint': ('유지보수', 'blue'), 'host': ('호스팅', 'line'), 'ssl': ('SSL', 'line'), 'app': ('앱', 'line'), 'pg': ('PG', 'line'), 'sms': ('SMS', 'line'), 'talk': ('알림톡', 'line')}
def cmt_ico(kind, days=None):
    if kind == 'cus': return '<span class="comment-ico new" title="고객 코멘트 (미확인)"><i class="ti ti-message-circle-2"></i></span>'
    if kind == 'staff': return f'<span class="comment-ico" title="담당자 코멘트"><i class="ti ti-message-circle"></i><small>{days}일전</small></span>'
    return '<span class="comment-ico" style="opacity:.3"><i class="ti ti-message-circle"></i></span>'
rows = []
data = [
    ('P2026-0031', '한빛교육그룹', 'hanbit.co.kr', '박지영', 'VIP', '010-1234-5678', '02-123-4567', '김기태', '8,800,000', '2026-11-20', '2027-01-15', ['web', 'host', 'domain', 'ssl', 'talk'], '디자인', 'blue', ('cus',), '2차 시안 확인중'),
    ('P2026-0030', 'ABC산업', 'abc-ind.co.kr', '김민수', '일반', '010-2222-3333', '', '묵', '6,600,000', '2026-11-05', '2026-12-30', ['web', 'host', 'maint', 'pg'], '개발', 'navy', ('staff', 3), ''),
    ('P2026-0029', '새하늘병원', 'saehaneul.kr', '이OO', '우수', '010-3333-4444', '02-555-1111', '김기태', '5,500,000', '2026-11-01', '2027-01-08', ['web', 'host', 'domain', 'ssl', 'maint'], '퍼블리싱', 'orange', ('staff', 12), '의료광고 심의 대기'),
    ('P2026-0028', '호랑이굴 엔터테인먼트', '', '정OO', '일반', '010-5555-6666', '', '유양희', '4,400,000', '2026-12-01', '2027-02-01', ['web'], '기획', 'gray', ('none',), ''),
    ('P2026-0027', '국립예술단체연합회', 'nafa.or.kr', '최OO', 'VIP', '010-7777-8888', '02-777-0000', '묵', '2,200,000', '2026-10-10', '2026-12-20', ['web', 'host', 'maint', 'sms'], '검수', 'green', ('cus',), ''),
    ('P2026-0026', '케미코무역', 'chemiko.co.kr', '한OO', '일반', '010-1111-2222', '02-555-1234', '김기태', '3,300,000', '2026-09-01', '2026-11-28', ['web', 'host', 'domain', 'ssl'], '완료', 'green', ('staff', 55), ''),
    ('P2026-0025', '넥스필', 'nexfileu.com', '송OO', '우수', '010-9999-0000', '', '묵', '7,700,000', '2026-10-15', '2026-12-22', ['web', 'host', 'domain', 'app', 'maint'], '개발', 'navy', ('staff', 1), '영문 원고 대기'),
    ('P2026-0024', '소망스터드용접', 'smstud.com', '강OO', '일반', '010-1212-3434', '', '김기태', '2,750,000', '2026-08-20', '2026-10-30', ['web', 'host', 'domain', 'ssl'], '완료', 'green', ('none',), ''),
]
HL = {'P2026-0031': ('g', 'PHP 8.1 · SSL 정상 · 백업 오늘 · 만료 D-352'), 'P2026-0030': ('y', 'SSL 만료 D-20 · 백업 2일 지연'), 'P2026-0029': ('y', '백업 2일 지연 · 외부 저장 없음'), 'P2026-0028': ('g', '신규'), 'P2026-0027': ('r', 'PHP 7.3 (EOL) · 백업 실패 · 마지막 수정 8개월 전'), 'P2026-0026': ('g', '정상'), 'P2026-0025': ('g', '정상'), 'P2026-0024': ('r', 'PHP 5.6 · SSL 없음 · 마지막 수정 2년 전 → 리뉴얼 제안')}
for d in data:
    site = f'<a href="https://{d[2]}" target="_blank" class="fc-main fs-xs">{d[2]}</a>' if d[2] else '<span class="fc-gray fs-xs">사이트 미정</span>'
    rows.append({'attrs': 'data-href="project_view.html"', 'cells': [
        pick(d[12], STAGES),
        (f'<b>{d[1]}</b><span class="sub">' + site + '</span>', 'class="l"'),
        (f'{d[3]}<span class="sub">{d[5]}' + (f' · {d[6]}' if d[6] else '') + '</span>', 'class="l"'),
        d[7], (d[8], 'class="r"'), (f'{d[9]}<span class="sub">{d[10]}</span>', 'class="l"'),
        *[('<b class="fc-main">O</b>' if k in d[11] else '<span class="fc-gray">-</span>') for k in SVC_COLS],
        health(*HL[d[0]]),
        cmt_ico(*d[14]),
        btn('수정', 'btn-white mini', 'project_form.html'),
    ]})
inner = search_bar([['진행단계 전체', '계약', '기획', '디자인', '퍼블리싱', '개발', '검수', '완료', '보류'], ['담당자 전체', '김기태', '묵', '유양희'], ['건강 전체', '양호', '주의', '위험'], ['구분 전체', '홈페이지', '쇼핑몰', 'ERP·솔루션', '앱', '이전·호스팅만'], ['이용서비스', '유지보수 정액', '호스팅', 'SSL', '앱', 'PG', 'SMS', '알림톡'], ['코멘트', '고객 코멘트 미확인', '7일 이상 코멘트 없음'], '|', inp(typ='date', cls='sm'), '<span>~</span>', inp(typ='date', cls='sm')], '업체명, 도메인, 고객명, 연락처')
inner += list_info(286, '<span class="fs-xs fc-gray">제목 클릭 → 정렬 · 행 클릭 → 상세</span>')
inner += table(['단계', '업체명 / 사이트', '고객명 / 연락처', '담당', '계약금액', '계약일 / 오픈일'] + [(n, 'class="oc" data-nosort') for n in ['호스팅', '도메인', 'SSL', '앱', '유지보수', 'PG', 'SMS', '알림톡']] + ['건강', '코멘트', ''], rows, check=True)
inner += list_btn('<div class="inline">' + btn('선택삭제', 'btn-red-line small') + '' + sel(['일괄변경', '계약', '기획', '디자인', '퍼블리싱', '개발', '검수', '완료', '보류'], 'md') + btn('적용', 'btn-white small') + btn('선택코멘트', 'btn-navy small', attrs='data-pop="#pop-bulk-cmt"') + '</div>', btn('신규 프로젝트', 'btn-main small', 'project_form.html'))
inner += paging()
bulk_cmt = popup('pop-bulk-cmt', '선택코멘트 · 프로젝트 3건', '<form data-demo>' + form_table([
    ('대상', '<span class="readonly">한빛교육그룹 · ABC산업 · 새하늘병원</span>'),
    ('코멘트', '<textarea style="height:90px">연말 휴무 안내: 12/31~1/2 휴무이며, 긴급 장애는 010-0000-0000으로 연락 주세요.</textarea>'),
    ('고객 공개', '<div class="chk-group"><label><input type="checkbox" checked> 마이페이지 코멘트에 공개</label></div>'),
    ('동시 발송', '<div class="chk-group"><label><input type="checkbox" checked> 알림톡</label><label><input type="checkbox"> SMS</label><label><input type="checkbox" checked> 메일</label></div><span class="help">코멘트 본문이 그대로 발송 · 템플릿은 안내 모듈의 "코멘트 알림"</span>'),
]) + '</form>', foot='<button type="button" class="btn-white" data-pop-close>닫기</button><button type="button" class="btn-main">등록 · 발송</button>', size='lg')
page('project_list.html', '프로젝트', 'project', box('프로젝트 목록', inner, '코멘트 아이콘: 빨간 깜박임 = 고객이 남긴 코멘트 미확인 · 회색 + N일전 = 담당자 마지막 코멘트', ''), actions=btn('신규 프로젝트', 'btn-main', 'project_form.html'), extra_pop=bulk_cmt)

# ---------------- 프로젝트 등록/수정 ----------------
emails = '<div id="email-list"><div class="inline mb10">' + inp('', 'pjy@hanbit.co.kr', 'md') + sel(['대표', '세금계산서', '기술'], 'sm') + btn('×', 'btn-red-line mini') + '</div><div class="inline mb10">' + inp('', 'tax@hanbit.co.kr', 'md') + sel(['세금계산서', '대표', '기술'], 'sm') + btn('×', 'btn-red-line mini') + '</div>' + btn('+ 이메일 추가', 'btn-white small') + '</div>'
basic = form_table([
    ('고객사', '<div class="inline">' + inp('cm_id', '한빛교육그룹', 'md') + btn('고객 검색', 'btn-navy small', attrs='data-pop="#pop-cus"') + '</div><span class="help">고객사가 없으면 비워두세요 — 아래 고객명·이메일·휴대전화로 <b>회원이 자동 생성</b>됩니다 (아이디·비밀번호는 알림톡으로 "정보수정 링크" 발송)</span>'),
    ('업체명<span class="req">*</span>', inp('ip_name', '한빛교육그룹', 'md') + '<span class="help">프로젝트명 = 업체명 (리뉴얼·추가 개발은 "계약 건"으로 구분)</span>', '사이트 주소', inp('ip_site', 'https://hanbit.co.kr', 'md')),
    ('고객명<span class="req">*</span>', '<div class="inline">' + inp('ip_charge', '박지영', 'sm') + sel(['일반', '우수', 'VIP', '주의'], 'xs') + '</div>', '휴대전화<span class="req">*</span>', '<div class="inline">' + inp('ip_hp', '010-1234-5678', 'sm') + inp('ip_tel', '02-123-4567', 'sm', '일반전화') + '</div>'),
    ('이메일', emails),
    ('구분', '<div class="chk-group"><label><input type="checkbox" checked> 홈페이지</label><label><input type="checkbox"> 쇼핑몰</label><label><input type="checkbox"> ERP·솔루션</label><label><input type="checkbox"> 앱</label><label><input type="checkbox"> 이전·호스팅만</label><label><input type="checkbox"> 기타</label></div>'),
    ('진행단계', '<div class="btn-toggle">' + ''.join(f'<button type="button"{" class=on" if s == "디자인" else ""}>{s}</button>' for s in ['계약', '기획', '디자인', '퍼블리싱', '개발', '검수', '완료', '보류']) + '</div>'),
    ('담당자', sel(['김기태', '유양희', '묵'], 'sm') + '<span class="help">1명 지정 · 단계별 담당은 일정 탭의 단계에 기록</span>', '라벨', '<div class="chk-group"><label><input type="checkbox" checked> <span class="plabel" style="color:#fff;background:#1d4ed8">중소성장서비스</span></label><label><input type="checkbox"> <span class="plabel" style="color:#fff;background:#15803d">바우처</span></label><label><input type="checkbox"> <span class="plabel" style="color:#1e2d3b;background:#fde68a">정부지원</span></label><label><input type="checkbox"> <span class="plabel" style="color:#fff;background:#dc2626">긴급</span></label></div>'),
    ('제작 옵션', '<div class="chk-group"><label><input type="checkbox" checked> 반응형</label><label><input type="checkbox"> 다국어</label><label><input type="checkbox"> 회원제</label><label><input type="checkbox"> 지도 API</label><label><input type="checkbox"> SNS 로그인</label><label><input type="checkbox"> PG 결제</label><label><input type="checkbox"> DB 이전</label></div>'),
    ('견적문의 연결', '<div class="inline">' + inp('ii_no', 'I2026-0188 · 한빛교육 홈페이지 문의', 'md') + btn('문의 검색', 'btn-white small') + '</div>'),
], col2=True)
sched = form_table([
    ('계약일', inp(typ='date', cls='sm', val='2026-11-20'), '개발 완료', inp(typ='date', cls='sm', val='2027-01-10')),
    ('검수 기간', '<div class="inline">' + inp(typ='date', cls='sm', val='2027-01-11') + '<span>~</span>' + inp(typ='date', cls='sm', val='2027-01-14') + '</div>', '실제 오픈일', inp(typ='date', cls='sm')),
    ('오픈 예정일', inp(typ='date', cls='sm', val='2027-01-15') + '<span class="fs-xs fc-gray ml10">목록·마이페이지 표시용</span>'),
], col2=True)
def pay_row(kind, amt, dt, st):
    return '<div class="pay-row">' + sel([kind, '계약금', '중도금', '추가금', '잔금', '기타'], 'full') + inp('', amt, 'full') + inp(typ='date', cls='full', val=dt) + ('<span>' + badge(st, 'green' if st == '입금' else 'orange') + ('' if st == '입금' else ' ' + btn('청구', 'btn-white mini', 'billing_form.html')) + '</span>') + btn('×', 'btn-red-line mini') + '</div>'
price = form_table([
    ('금액 항목', pay_row('계약금', '2,904,000', '2026-11-20', '입금') + pay_row('중도금', '2,904,000', '2026-12-05', '입금') + pay_row('잔금', '3,872,000', '2027-01-15', '미입금') + btn('+ 항목 추가', 'btn-white small') + '<span class="help">모든 금액은 <b>부가세 포함</b> · 일자는 예정일, 입금되면 장부에서 자동으로 "입금" 표시</span>'),
    ('합계', '<b class="fc-main" style="font-size:16px">9,680,000원</b> <span class="fc-gray fs-xs">(VAT 포함 · 공급가 8,800,000 · 세액 880,000)</span>'),
], )
hosting = form_table([
    ('호스팅', '<div class="chk-group"><label><input type="radio" name="ho" checked> 이지워크 호스팅</label><label><input type="radio" name="ho"> 고객 자체</label><label><input type="radio" name="ho"> 없음</label></div>'),
    ('상품 · 서버', '<div class="inline">' + sel(['이지워크 호스팅 1G (132,000)', '2G (198,000)', '3G (264,000)', '5G (396,000)', '10G (660,000)', '카페24 대행'], 'md') + sel(['디딤 2번', '디딤 1번', '카페24'], 'sm') + inp('', '/home/hanbit', 'sm', '경로') + '</div>'),
    ('기간', '<div class="inline">' + inp(typ='date', cls='sm', val='2026-12-01') + '<span>~</span>' + inp(typ='date', cls='sm', val='2027-11-30') + '<span class="fs-xs fc-gray">잔여 352일 · 만료 30일 전 안내 자동</span></div>'),
    ('FTP', '<div class="inline">' + inp('', 'ftp.hanbit.co.kr', 'md', '호스트') + inp('', 'hanbit', 'sm', '아이디') + inp('', '', 'sm', '비밀번호', 'password') + inp('', '21', 'xs', '포트') + '</div>'),
    ('DB', '<div class="inline">' + inp('', 'localhost', 'md', '호스트') + inp('', 'hanbit', 'sm', '아이디') + inp('', '', 'sm', '비밀번호', 'password') + inp('', 'hanbit_db', 'sm', 'DB명') + '</div>'),
    ('이전 이력', '<span class="fs-xs fc-gray">2021-02 디딤 1번 → 2026-06 디딤 2번 (서버 장애 복구)</span> ' + btn('+ 이전 기록', 'btn-white mini')),
    ('메모', '<textarea style="height:50px"></textarea>'),
])
def multi_tbl(hdr, rows_, add_label, note=''):
    return table(hdr, rows_) + list_btn(btn('+ ' + add_label, 'btn-white small'), f'<span class="fs-xs fc-gray">{note}</span>')
domain = multi_tbl(['#', '도메인', '등록기관', '명의', '기관 계정', '시작일', '만료일', '금액(원/년)', ''], [
    ['1', inp('', 'hanbit.co.kr', 'md'), sel(['가비아', '후이즈', '카페24', '고객 자체'], 'sm'), sel(['이지워크 대행', '고객 명의'], 'sm'), '<div class="inline">' + inp('', 'hanbit', 'xs', '아이디') + inp('', '', 'xs', '비밀번호', 'password') + '</div>', inp(typ='date', cls='sm', val='2026-12-01'), inp(typ='date', cls='sm', val='2027-11-30'), inp('', '22,000', 'xs'), btn('삭제', 'btn-red-line mini')],
    ['2', inp('', 'hanbit.com', 'md'), sel(['가비아', '후이즈', '카페24', '고객 자체'], 'sm'), sel(['고객 명의', '이지워크 대행'], 'sm'), '<div class="inline">' + inp('', '', 'xs', '아이디') + inp('', '', 'xs', '비밀번호', 'password') + '</div>', inp(typ='date', cls='sm'), inp(typ='date', cls='sm'), inp('', '', 'xs'), btn('삭제', 'btn-red-line mini')],
], '도메인 추가', '개수 제한 없음')
ssl = multi_tbl(['#', '도메인', '종류', '발급처', '시작일', '만료일', '금액(원/년)', '자동갱신', ''], [
    ['1', sel(['hanbit.co.kr', 'hanbit.com'], 'md'), sel(['유서트 DV', '유서트 OV', '와일드카드', "Let's Encrypt"], 'sm'), inp('', 'UC-2026-87990', 'sm', '주문번호'), inp(typ='date', cls='sm', val='2026-12-01'), inp(typ='date', cls='sm', val='2027-11-30'), inp('', '110,000', 'xs'), '<input type="checkbox" checked>', btn('삭제', 'btn-red-line mini')],
    ['2', sel(['hanbit.com', 'hanbit.co.kr'], 'md'), sel(["Let's Encrypt", '유서트 DV'], 'sm'), inp('', '', 'sm'), inp(typ='date', cls='sm'), inp(typ='date', cls='sm'), inp('', '0', 'xs'), '<input type="checkbox" checked>', btn('삭제', 'btn-red-line mini')],
], 'SSL 추가', '도메인마다 1개 · 자동 발급은 서버관리 > SSL')
app = multi_tbl(['#', '앱', '플랫폼', '스토어 계정', '시작일', '만료일', '금액(원/년)', ''], [
    ['1', inp('', '한빛교육 앱', 'md'), sel(['안드로이드 + iOS', '안드로이드', 'iOS'], 'sm'), '<div class="inline">' + inp('', 'hanbit.dev@gmail.com', 'md') + inp('', '', 'xs', '비밀번호', 'password') + '</div>', inp(typ='date', cls='sm', val='2026-12-01'), inp(typ='date', cls='sm', val='2027-11-30'), inp('', '440,000', 'xs'), btn('삭제', 'btn-red-line mini')],
], '앱 추가', '여러 개 가능 (학원 앱·강사 앱 등)')
maint = form_table([
    ('유지보수', '<div class="inline">' + sel(['없음', '정액 베이직 (110,000/월)', '정액 스탠다드 (220,000/월)', '정액 프리미엄 (330,000/월)', '정액 엔터프라이즈 (550,000/월)', '건별'], 'md') + inp(typ='date', cls='sm') + '<span>~</span>' + inp(typ='date', cls='sm') + '</div>'),
    ('메모', '<textarea style="height:50px"></textarea>'),
])
tax = form_table([
    ('사업자', '<div class="inline">' + sel(['한빛교육(주) 123-45-67890', '+ 새 사업자'], 'md') + btn('회원관리에서 편집', 'btn-white small', 'customer_form.html') + '</div><span class="help">사업자 정보는 회원(고객)에 붙어 있고 프로젝트는 선택만 · 계산서 이메일은 위 이메일 중 "세금계산서" 구분</span>'),
])
memo = form_table([('내부 메모', '<textarea></textarea><span class="help">고객에게 노출되지 않는 내부용 메모입니다.</span>'), ('첨부파일', '<div class="filebox"><input type="text" class="upload-name" readonly placeholder="계약서, 기획서 등"><label class="btn-white" for="f1">파일 선택</label><input type="file" id="f1" multiple></div>')])
FORM_SECS = [
    ('t-basic', '기본정보', basic),
    ('t-sched', '일정', sched),
    ('t-price', '계약금액', price),
    ('t-host', '호스팅', hosting),
    ('t-domain', '도메인', domain),
    ('t-ssl', 'SSL', ssl),
    ('t-app', '앱', app),
    ('t-maint', '유지보수', maint),
    ('t-tax', '세금계산서', tax),
    ('t-memo', '메모·파일', memo),
    ('t-open', '고객 공개', form_table([('마이페이지 공개', '<div class="chk-group"><label><input type="checkbox" checked> 진행단계</label><label><input type="checkbox" checked> 일정</label><label><input type="checkbox" checked> 담당자 연락처</label><label><input type="checkbox" checked> 스토리보드</label><label><input type="checkbox" checked> 시안·파일</label><label><input type="checkbox" checked> 코멘트</label><label><input type="checkbox" checked> 결제·청구</label><label><input type="checkbox" checked> 이용서비스·만료일</label></div><span class="help">프로젝트 설정 > 기본값이 기본으로 들어오고, 이 업체만 다르게 하려면 여기서 끄세요.</span>')])),
]
body = '<form data-demo>\n' + ''.join(box(nm, con) for _, nm, con in FORM_SECS) + '\t<div class="form-btn">' + btn('목록', 'btn-white', 'project_list.html') + '<button type="submit" class="btn-main">저장</button></div>\n</form>\n'
cus_pop = popup('pop-cus', '고객 검색', search_bar([], '업체명, 사업자번호, 담당자, 연락처') + table(['업체명', '담당자', '연락처', '프로젝트', ''], [
    ['한빛교육그룹', '박지영', '010-1234-5678', '6', btn('선택', 'btn-main mini')],
    ['ABC산업', '김민수', '010-2222-3333', '3', btn('선택', 'btn-main mini')],
    ['대한학원', '박OO', '010-4444-5555', '1', btn('선택', 'btn-main mini')],
]) + '<p class="fs-xs fc-gray" style="padding:10px 16px">없으면 닫고 그냥 입력하세요 — 저장 시 회원이 자동 생성됩니다</p>', foot='<button type="button" class="btn-white" data-pop-close>닫기</button>')
page('project_form.html', '프로젝트 등록', 'project', body, h2_small='P2026-0031 수정', extra_pop=cus_pop)

# ---------------- 프로젝트 상세 ----------------
summary = ''
info = form_table([
    ('프로젝트명', '<b class="fs-lg">한빛교육그룹</b> <a href="https://hanbit.co.kr" target="_blank" class="fs-sm fc-main"><i class="ti ti-external-link"></i> hanbit.co.kr</a> <span class="fc-gray fs-xs ml10">P2026-0031 · 등록 2026-11-20 · 담당 김기태</span>', '기능', btn('수정', 'btn-navy small', 'project_form.html') + btn('호스팅 수정', 'btn-white small', 'hosting_list.html') + btn('목록', 'btn-white small', 'project_list.html')),
    ('건강도', health('g', '') + ' <span class="fs-xs fc-gray">PHP 8.1 · SSL 정상(D-352) · 백업 오늘 03:02 · 외부 저장 O · 마지막 수정 12-10</span> ' + btn('타겟 업체로', 'btn-white mini', 'target_list.html'), '백업', '12-24 03:02 · 850MB · 디딤+S3 ' + badge('정상', 'green')),
    ('진행단계', steps(['계약', '기획', '디자인', '퍼블리싱', '개발', '검수', '완료'], 2)),
    ('고객사', '<a href="customer_view.html" class="fc-main">한빛교육그룹</a> · 한빛교육(주) 123-45-67890', '이메일', 'pjy@hanbit.co.kr (대표) · tax@hanbit.co.kr (세금계산서)'),
    ('구분', '홈페이지 · 반응형 · 회원제 · 지도 API', '견적문의', '<a href="inquiry_view.html" class="fc-main">I2026-0188</a>'),
    ('계약일', '2026-11-20', '개발 완료', '2027-01-10 · 검수 01-11~01-14 · 오픈 01-15'),
    ('계약금', '2,904,000 ' + badge('입금 11-20', 'green'), '중도금', '2,904,000 ' + badge('입금 12-05', 'green')),
    ('잔금', '3,872,000 ' + badge('미입금', 'orange') + ' ' + btn('청구', 'btn-white mini', 'billing_form.html'), '세금계산서', '2건 발행 · <a href="tax_list.html" class="fc-main">보기</a>'),
], col2=True)
svc = table(['서비스', '내용', '기간', '잔여', '금액', '상태', ''], [
    [badge('호스팅', 'navy'), ('<a href="hosting_view.html" class="tit">디딤 2번 · 이지워크 1G · /home/hanbit</a>', 'class="l"'), '2026-12-01 ~ 2027-11-30', '352일', '132,000/년', badge('이용중', 'green'), btn('FTP', 'btn-white mini') + ' ' + btn('견적', 'btn-white mini', 'service_estimate_form.html')],
    [badge('도메인', 'blue'), ('<a href="domain_view.html" class="tit">hanbit.co.kr (가비아 · 이지워크 대행)</a>', 'class="l"'), '2026-12-01 ~ 2027-11-30', '352일', '22,000/년', badge('이용중', 'green'), btn('견적', 'btn-white mini', 'service_estimate_form.html')],
    [badge('도메인', 'blue'), ('<a href="domain_view.html" class="tit">hanbit.com (고객 명의)</a>', 'class="l"'), '-', '-', '-', badge('고객 관리', 'gray'), ''],
    [badge('SSL', 'line'), ('<a href="ssl_view.html" class="tit">hanbit.co.kr · 유서트 DV</a>', 'class="l"'), '2026-12-01 ~ 2027-11-30', '352일', '110,000/년', badge('이용중', 'green'), btn('재발급', 'btn-white mini', 'ssl_list.html')],
    [badge('SSL', 'line'), ('<a href="ssl_view.html" class="tit">hanbit.com · Let\'s Encrypt</a>', 'class="l"'), '자동 갱신', '-', '0', badge('이용중', 'green'), ''],
    [badge('앱', 'line'), ('<a href="app_view.html" class="tit">한빛교육 앱 · 안드로이드+iOS</a>', 'class="l"'), '2026-12-01 ~ 2027-11-30', '352일', '440,000/년', badge('이용중', 'green'), btn('견적', 'btn-white mini', 'service_estimate_form.html')],
    [badge('유지보수', 'orange'), ('-', 'class="l"'), '-', '-', '-', badge('미계약', 'gray'), btn('계약 등록', 'btn-navy mini', 'maintenance_list.html')],
], check=True) + list_btn(btn('선택 항목 견적서', 'btn-navy small', 'service_estimate_form.html') + btn('선택 항목 거래명세서', 'btn-white small', 'service_estimate_form.html') + btn('선택 만료 안내', 'btn-white small', 'hosting_notice.html'), '<span class="fs-xs fc-gray">호스팅·도메인·SSL을 체크해서 견적서 1장으로 · 금액은 요금표 기본가, 계약가가 있으면 계약가</span>')
sch = table(['단계', '예정', '완료', '담당', '상태'], [
    ['기획', '2026-11-30', '2026-11-28', '유양희', badge('완료', 'green')],
    ['디자인', '2026-12-20', '-', '김기태', badge('진행중', 'blue')],
    ['퍼블리싱', '2027-01-03', '-', '김기태', badge('대기', 'gray')],
    ['개발', '2027-01-10', '-', '묵', badge('대기', 'gray')],
    ['검수', '2027-01-11 ~ 01-14', '-', '전체', badge('대기', 'gray')],
    ['오픈', '2027-01-15', '-', '김기태', badge('대기', 'gray')],
])
# 스토리보드
sb_rows = []
for depth, name, kind, desc, ref, st, who in [
    (0, '메인', '디자인', '메인 비주얼(영상) · 학원 소개 · 과정 4종 · 공지 · 상담 배너', 'https://example-academy.com', '시안 2차', '김기태'),
    (0, '학원소개', '폴더', '', '', '', ''), (1, '인사말', '디자인', '원장 사진 + 인사말 원고 (고객 제공)', '', '원고 대기', '유양희'), (1, '시설안내', '갤러리', '강의실·자습실 사진 12장', '', '확정', '유양희'), (1, '오시는길', '디자인', '카카오맵 · 주차 안내', '', '확정', '유양희'),
    (0, '교육과정', '폴더', '', '', '', ''), (1, '과정 소개', '게시판', '과정별 상세 (커리큘럼 표 · 시간표 · 수강료)', 'sncook.or.kr 과정소개 참고', '확정', '유양희'), (1, '강사진', '갤러리', '강사 프로필 카드', '', '확정', '김기태'),
    (0, '수강신청', '폼', '과정 선택 → 신청 → 알림톡 접수 안내 → ERP 문의로', '', '확정', '묵'),
    (0, '커뮤니티', '폴더', '', '', '', ''), (1, '공지사항', '게시판', 'basic 스킨', '', '확정', '묵'), (1, '수강후기', '웹진', '사진+후기 · 관리자 승인 후 노출', '', '검토중', '묵'),
]:
    ind = '&nbsp;&nbsp;&nbsp;&nbsp;└ ' if depth else '<i class="ti ti-grip-vertical fc-gray"></i> '
    tc = {'디자인': 'blue', '게시판': 'navy', '갤러리': 'navy', '웹진': 'navy', '폼': 'orange', '폴더': 'gray'}[kind]
    sc = {'확정': 'green', '시안 2차': 'blue', '원고 대기': 'orange', '검토중': 'gray', '': 'gray'}[st]
    sb_rows.append([(f'{ind}<b>{name}</b>', 'class="l"'), badge(kind, tc), (desc, 'class="l fs-xs"'), (f'<a href="#" class="fc-main fs-xs">{ref}</a>' if ref else '', 'class="l"'), badge(st, sc) if st else '', who, btn('편집', 'btn-white mini', attrs='data-pop="#pop-sb"') if kind != '폴더' else btn('편집', 'btn-white mini', attrs='data-pop="#pop-sb"')])
storyboard = table(['페이지', '종류', '내용 · 구성', '참고', '상태', '담당', ''], sb_rows) + list_btn(btn('+ 페이지 추가', 'btn-main small', attrs='data-pop="#pop-sb"') + btn('+ 하위 추가', 'btn-white small', attrs='data-pop="#pop-sb"') + btn('견적서 메뉴에서 가져오기', 'btn-white small') + btn('사이트설정 메뉴로 내보내기', 'btn-white small'), '<span class="fs-xs fc-gray">스토리보드 = 사이트맵 + 페이지별 기획 · 확정되면 사이트설정 메뉴 트리로 그대로 생성 · 고객 마이페이지에서 열람·의견</span>')
sb_pop = popup('pop-sb', '스토리보드 · 페이지 편집', '<form data-demo>' + form_table([
    ('페이지명', inp('', '인사말', 'md'), '상위', sel(['학원소개', '(최상위)', '교육과정', '커뮤니티'], 'sm')),
    ('종류', '<div class="chk-group"><label><input type="radio" name="sk" checked> 디자인</label><label><input type="radio" name="sk"> 게시판</label><label><input type="radio" name="sk"> 갤러리</label><label><input type="radio" name="sk"> 웹진</label><label><input type="radio" name="sk"> 폼</label><label><input type="radio" name="sk"> 링크</label><label><input type="radio" name="sk"> 폴더</label></div>', '상태', sel(['원고 대기', '검토중', '확정', '시안 1차', '시안 2차', '고객 승인'], 'sm')),
    ('내용 · 구성', '<textarea style="height:90px">원장 사진(좌) + 인사말 원고(우). 원고는 고객 제공 · 하단에 학원 연혁 3줄</textarea>'),
    ('참고 URL', inp('', '', 'lg', '벤치마킹 사이트 · 이전 사이트 페이지')),
    ('와이어프레임 · 시안', '<div class="filebox"><input type="text" class="upload-name" readonly value="greeting_wire.png"><label class="btn-white" for="sb-f">파일</label><input type="file" id="sb-f" multiple></div>'),
    ('담당', sel(['유양희', '김기태', '묵'], 'sm'), '고객 열람', '<div class="chk-group"><label><input type="checkbox" checked> 마이페이지 공개</label></div>'),
], col2=True) + '</form>', size='md')
# 코멘트 (공용 테이블 : 대상 = 프로젝트/요청/제안/청구… · 채널 · 공개 여부)
cmt = '''\t<div class="search-bar" style="margin:0 0 10px">''' + sel(['전체', '고객 코멘트', '담당자 코멘트', '시스템(발송·단계)'], 'sm') + sel(['이 프로젝트', '같은 고객 전체 (유지보수·청구 포함)'], 'md') + '''<label class="fs-xs"><input type="checkbox" checked> 비공개 포함</label></div>
\t<ul class="comment-list">
\t\t<li class="cus"><span class="who">박지영<small>고객 · 마이페이지</small></span><span>1차 시안 확인했습니다. 색상은 조금 더 진하게 가주세요. ''' + badge('미확인', 'red') + '''</span><span class="date">12-13 09:40 ''' + btn('확인', 'btn-white mini') + '''</span></li>
\t\t<li><span class="who">김기태<small>디자인 · 공개</small></span><span>2차 시안 업로드했습니다. 메인 비주얼 2안 중 선택 부탁드립니다.<div class="cmt-imgs"><a href="../assets/img/main_v2_1.svg" data-lightbox title="main_v2_1.jpg"><img src="../assets/img/main_v2_1.svg" alt=""></a><a href="../assets/img/main_v2_2.svg" data-lightbox title="main_v2_2.jpg"><img src="../assets/img/main_v2_2.svg" alt=""></a></div><ul class="cmt-files"><li><i class="ti ti-file"></i><a href="#" download>기획안_v3.hwp</a><small>3.4MB · 12-12 17:20</small></li></ul> <span class="fs-xs fc-gray">· 알림톡 발송됨</span></span><span class="date">12-12 17:20</span></li>
\t\t<li class="private"><span class="who">유양희<small>기획 · 비공개</small></span><span>고객 요청 : 서브페이지 인사말에 대표 사진 추가. 사진 파일 받으면 전달하겠습니다.</span><span class="date">12-11 10:05</span></li>
\t\t<li class="sys"><span class="who">시스템<small>안내</small></span><span>중도금 입금 확인 알림톡 발송 (010-1234-5678)</span><span class="date">12-05 14:31</span></li>
\t</ul>
\t<form class="comment-write" data-demo>
\t\t<div style="flex:1">
\t\t\t<div class="inline mb10">''' + sel(['코멘트 템플릿', '시안 확인 요청', '원고 요청', '검수 요청', '오픈 안내', '잔금 안내'], 'md') + '''<div class="chk-group"><label><input type="radio" name="cv" checked> 고객 공개</label><label><input type="radio" name="cv"> 비공개 (내부)</label></div></div>
\t\t\t<textarea placeholder="코멘트 입력"></textarea>
\t\t\t<div class="inline mt10"><span class="fs-xs fc-gray">동시 발송</span><div class="chk-group"><label><input type="checkbox" checked> 알림톡</label><label><input type="checkbox"> SMS</label><label><input type="checkbox"> 메일</label></div><div class="filebox" style="width:220px"><input type="text" class="upload-name" readonly placeholder="첨부"><label class="btn-white mini" for="cf">파일</label><input type="file" id="cf"></div></div>
\t\t</div>
\t\t<button type="submit" class="btn-navy">등록</button>
\t</form>
'''
files = table(['파일명', '구분', '용량', '등록자', '등록일', ''], [
    [('계약서_한빛교육_20261120.pdf', 'class="l"'), '계약', '1.2MB', '유양희', '2026-11-20', btn('다운', 'btn-white mini')],
    [('기획안_v3.hwp', 'class="l"'), '기획', '3.4MB', '유양희', '2026-11-28', btn('다운', 'btn-white mini')],
    [('main_v2.jpg', 'class="l"'), '디자인', '2.1MB', '김기태', '2026-12-12', btn('다운', 'btn-white mini')],
])
# 계정(고객) 이력
acct = stats([('이 고객의 프로젝트', '2', '건', True), ('누적 입금', '18,260,000', '원'), ('미수금', '3,872,000', '원'), ('거래 기간', '5', '년')]) + box('프로젝트', table(['번호', '프로젝트', '구분', '기간', '금액', '상태'], [[('<b>P2026-0031</b> (현재)', 'class="l"'), ('한빛교육그룹 홈페이지 리뉴얼', 'class="l"'), '리뉴얼', '2026-11 ~ 2027-01', ('9,680,000', 'class="r"'), badge('디자인', 'blue')], [('<a href="project_view.html">P2024-0102</a>', 'class="l"'), ('한빛교육 입학상담 앱', 'class="l"'), '앱', '2024-03 ~ 2024-05', ('3,300,000', 'class="r"'), badge('완료', 'green')], [('<a href="project_view.html">P2021-0008</a>', 'class="l"'), ('한빛교육그룹 홈페이지 (신규)', 'class="l"'), '신규', '2021-02 ~ 2021-04', ('5,280,000', 'class="r"'), badge('완료', 'green')]])) + box('입금 내역', table(['일자', '내용', '금액', '출처', '계산서'], [['2026-12-05', ('중도금 (P2026-0031)', 'class="l"'), ('2,904,000', 'class="r"'), '계좌', badge('발행', 'green')], ['2026-11-20', ('계약금 (P2026-0031)', 'class="l"'), ('2,904,000', 'class="r"'), '계좌', badge('발행', 'green')], ['2026-12-01', ('호스팅·도메인·SSL 1년', 'class="l"'), ('264,000', 'class="r"'), '카드', badge('카드전표', 'gray')], ['2024-05-30', ('앱 잔금 (P2024-0102)', 'class="l"'), ('1,650,000', 'class="r"'), '계좌', badge('발행', 'green')]]) + list_btn(btn('입금 장부에서 보기', 'btn-white small', 'books_list.html'), '')) + box('요청 · 코멘트', table(['일자', '구분', '내용', '처리'], [['2026-12-13', badge('코멘트', 'red'), ('1차 시안 색상 진하게 (고객)', 'class="l"'), '미확인'], ['2026-10-02', badge('건별 요청', 'line'), ('팝업 교체 (무료 처리)', 'class="l"'), '완료'], ['2026-06-15', badge('장애', 'orange'), ('서버 이전 · 디딤 2번 이전', 'class="l"'), '완료']]))
hist = table(['일시', '구분', '내용', '처리자'], [
    ['12-13 09:40', badge('코멘트', 'red'), ('고객 코멘트 등록 (마이페이지)', 'class="l"'), '박지영'],
    ['12-12 17:20', badge('코멘트', 'gray'), ('2차 시안 업로드 · 알림톡 발송', 'class="l"'), '김기태'],
    ['12-10 09:00', badge('단계', 'blue'), ('기획 → 디자인 단계 변경', 'class="l"'), '유양희'],
    ['12-05 14:30', badge('입금', 'green'), ('중도금 2,904,000원 입금 확인 (계좌 자동)', 'class="l"'), '시스템'],
    ['11-20 11:00', badge('등록', 'navy'), ('프로젝트 등록 · 회원 자동 생성 (pjy@hanbit.co.kr)', 'class="l"'), '유양희'],
])
body = summary + tabs([
    ('v-info', '기본정보', info),
    ('v-jobs', '계약 건 (2)', table(['건', '구분', '기간', '계약금액', '단계', '담당', '계산서', ''], [
        ['2', badge('리뉴얼', 'blue'), '2026-11-20 ~ 2027-01-15', ('9,680,000', 'class="r"'), badge('디자인', 'blue'), '김기태', '2 / 3건', btn('상세', 'btn-white mini')],
        ['1', badge('신규 제작', 'navy'), '2021-02-01 ~ 2021-04-30', ('5,280,000', 'class="r"'), badge('완료', 'green'), '유양희', '3 / 3건', btn('상세', 'btn-white mini')],
    ]) + list_btn(btn('+ 건 추가 (리뉴얼·추가 개발·이전)', 'btn-main small'), '<span class="fs-xs fc-gray">프로젝트 = 홈페이지 1개 · 제작·리뉴얼·이전은 "건"으로 쌓임</span>')),
    ('v-sb', '스토리보드 (12)', storyboard),
    ('v-svc', '이용서비스', svc),
    ('v-sch', '일정', sch),
    ('v-cmt', '코멘트 (4)', cmt),
    ('v-file', '파일 (3)', files),
    ('v-acct', '계정 이력', acct),
    ('v-hist', '이력', hist),
])
page('project_view.html', '프로젝트 상세', 'project', body, actions=btn('고객 안내 발송', 'btn-white', attrs='data-pop="#pop-send"') + btn('수정', 'btn-navy', 'project_form.html') + btn('목록', 'btn-white', 'project_list.html'),
     extra_pop=sb_pop + popup('pop-send', '고객 안내 발송', form_table([
         ('템플릿', sel(['프로젝트 이용방법 안내', 'FTP 정보 안내', '호스팅 이용안내', '시안 확인 요청', '잔금 입금 안내'], 'md')),
         ('수신자', '<div class="chk-group"><label><input type="checkbox" checked> 박지영 (대표담당)</label><label><input type="checkbox"> 기술담당</label></div>'),
         ('채널', '<div class="chk-group"><label><input type="checkbox" checked> 이메일</label><label><input type="checkbox" checked> 알림톡</label><label><input type="checkbox"> 마이페이지 알림</label></div>'),
         ('내용', '<textarea>[이지워크] 한빛교육그룹 홈페이지 2차 시안이 등록되었습니다. 마이페이지에서 확인해 주세요.</textarea>'),
     ]), foot='<button type="button" class="btn-white" data-pop-close>취소</button><button type="button" class="btn-main">발송</button>'))

# ---------------- 일정표 ----------------
cal = '\t<table class="list-table" style="table-layout:fixed">\n\t\t<thead><tr>' + ''.join(f'<th>{d}</th>' for d in ['일', '월', '화', '수', '목', '금', '토']) + '</tr></thead>\n\t\t<tbody>\n'
weeks = [
    ['', '1', '2', '3', '4', '5', '6'],
    ['7', '8', '9', '10', '11', '12', '13'],
    ['14', '15', '16', '17', '18', '19', '20'],
    ['21', '22', '23', '24', '25', '26', '27'],
    ['28', '29', '30', '31', '', '', ''],
]
events = {'10': [('blue', '한빛 디자인 시작')], '12': [('gray', '케미코 완료')], '15': [('navy', '한빛 2차 시안 승인')], '20': [('green', '국립예술 검수'), ('red', '대한학원 도메인 만료')], '22': [('navy', '넥스필 개발 완료')], '25': [('orange', '케미코 호스팅 만료')], '30': [('navy', 'ABC산업 오픈')]}
for w in weeks:
    cal += '\t\t<tr>'
    for d in w:
        ev = ''.join(f'<span class="badge {c}" style="display:block;margin-top:3px;text-align:left">{t}</span>' for c, t in events.get(d, []))
        style = ' style="background:#fffbea"' if d == '13' else ''
        cal += f'<td class="l" style="height:90px;vertical-align:top;padding:6px"{style}><b class="fs-xs">{d}</b>{ev}</td>'
    cal += '</tr>\n'
cal += '\t\t</tbody>\n\t</table>\n'
body = box('2026년 12월', cal, '프로젝트 일정 · 만료일 · 회사 일정 통합', btn('‹ 11월', 'btn-white small') + btn('오늘', 'btn-navy small') + btn('1월 ›', 'btn-white small') + sel(['전체', '프로젝트만', '만료일만', '회사 일정만'], 'sm'))
page('project_schedule.html', '일정표', 'project', body)
