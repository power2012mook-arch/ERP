# -*- coding: utf-8 -*-
"""관리자 1부 : 로그인 / 대시보드 / 프로젝트"""
from gen_common import *

def plabel(n, fc, bg):
    return f' <span class="plabel" style="color:{fc};background:{bg}">{n}</span>'

# ---------------- 로그인 ----------------
login = head('로그인') + '''<div id="login">
	<div class="login-box">
		<h1>EasyWork<span>이그리프 ERP 관리자</span></h1>
		<form class="login-form" data-demo>
			<input type="text" placeholder="아이디" autocomplete="username">
			<input type="password" placeholder="비밀번호" autocomplete="current-password">
			<div class="opt"><label><input type="checkbox"> 아이디 저장</label><a href="#">비밀번호 찾기</a></div>
			<button type="submit" class="btn-navy large block">로그인</button>
		</form>
		<p class="copy">© (주)이그리프 · 직원 전용 시스템입니다.</p>
	</div>
</div>
<script src="../assets/js/ui.js"></script>
</body>
</html>
'''
open(os.path.join(OUT, 'admin', 'login.html'), 'w', encoding='utf-8').write(login)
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
\t\t\t\t<a href="project_form.html"><i class="fa-regular fa-folder-plus"></i>프로젝트</a>
\t\t\t\t<a href="inquiry_view.html"><i class="fa-regular fa-envelope-open-text"></i>견적문의</a>
\t\t\t\t<a href="as_form.html"><i class="fa-regular fa-screwdriver-wrench"></i>AS·수정요청</a>
\t\t\t\t<a href="customer_form.html"><i class="fa-regular fa-building"></i>고객</a>
\t\t\t\t<a href="tax_form.html"><i class="fa-regular fa-file-invoice"></i>세금계산서</a>
\t\t\t\t<a href="board_form.html"><i class="fa-regular fa-pen-to-square"></i>게시글</a>
\t\t\t</div>
''', foot='<button type="button" class="btn-white" data-pop-close>닫기</button>', size='sm'))

# ---------------- 프로젝트 목록 ----------------
LABELS = {'P2026-0031': plabel('중소성장서비스', '#fff', '#1d4ed8'), 'P2026-0029': plabel('바우처', '#fff', '#15803d'), 'P2026-0027': plabel('정부지원', '#1e2d3b', '#fde68a'), 'P2026-0030': plabel('긴급', '#fff', '#dc2626')}
rows = []
data = [
    ('P2026-0031', '한빛교육그룹', '한빛교육그룹 홈페이지', 'hanbit.co.kr', '박지영', '디자인', 1, '김기태', '2026-11-20', '2027-01-15', '8,800,000', 'blue'),
    ('P2026-0030', 'ABC산업', 'ABC산업 리뉴얼', 'abc-ind.co.kr', '김민수', '개발', 2, '묵', '2026-11-05', '2026-12-30', '6,600,000', 'navy'),
    ('P2026-0029', '새하늘병원', '새하늘병원 홈페이지', 'saehaneul.kr', '이OO', '퍼블리싱', 2, '김기태', '2026-11-01', '2027-01-08', '5,500,000', 'orange'),
    ('P2026-0028', '호랑이굴 엔터테인먼트', '호랑이굴 홈페이지', '-', '정OO', '기획', 0, '유양희', '2026-12-01', '2027-02-01', '4,400,000', 'gray'),
    ('P2026-0027', '국립예술단체연합회', '공연일정 달력 게시판', 'nafa.or.kr', '최OO', '검수', 4, '묵', '2026-10-10', '2026-12-20', '2,200,000', 'green'),
    ('P2026-0026', '케미코무역', '케미코 메인 리뉴얼', 'chemiko.co.kr', '한OO', '완료', 5, '김기태', '2026-09-01', '2026-11-28', '3,300,000', 'green'),
    ('P2026-0025', '넥스필', '넥스필 유럽 영문 사이트', 'nexfileu.com', '송OO', '개발', 3, '묵', '2026-10-15', '2026-12-22', '7,700,000', 'navy'),
    ('P2026-0024', '소망스터드용접', '사이트 재구축', 'smstud.com', '강OO', '완료', 5, '김기태', '2026-08-20', '2026-10-30', '2,750,000', 'green'),
]
for d in data:
    rows.append([
        f'<a href="project_view.html" class="tit">{d[0]}</a>', (f'<a href="project_view.html" class="tit">{d[2]}</a>' + LABELS.get(d[0], '') + f'<span class="sub">{d[1]} · {d[3]}</span>', 'class="l"'),
        d[4], badge(d[5], d[11]), d[7], d[8], d[9], (d[10], 'class="r"'),
        '<span class="inline">' + badge('H', 'line') + badge('D', 'line') + badge('M', 'line') + '</span>',
        btn('상세', href='project_view.html') + ' ' + btn('수정', href='project_form.html'),
    ])
inner = search_bar([['진행단계 전체', '계약', '기획', '디자인', '퍼블리싱', '개발', '검수', '완료', '보류'], ['담당자 전체', '김기태', '묵', '유양희'], ['구분 전체', '홈페이지', '쇼핑몰', 'ERP·솔루션', '앱', '유지보수'], '|', inp(typ='date', cls='sm'), '<span>~</span>', inp(typ='date', cls='sm')], '업체명, 프로젝트명, 도메인, 담당자')
inner += list_info(286, '정렬: ' + sel(['최근등록순', '오픈일순', '업체명순'], 'sm'))
inner += table(['번호', '프로젝트 / 업체', '고객담당', '단계', '담당', '시작일', '오픈예정', '계약금액', '부가서비스', '관리'], rows, check=True)
inner += list_btn(btn('선택 삭제', 'btn-red-line small') + btn('엑셀 다운로드', 'btn-white small'), btn('신규 프로젝트', 'btn-main small', 'project_form.html'))
inner += paging()
page('project_list.html', '프로젝트', 'project', box('프로젝트 목록', inner, 'H 호스팅 · D 도메인 · M 유지보수', ''), actions=btn('신규 프로젝트', 'btn-main', 'project_form.html'))

# ---------------- 프로젝트 등록/수정 ----------------
basic = form_table([
    ('고객사<span class="req">*</span>', '<div class="inline">' + inp('cm_id', '한빛교육그룹', 'md') + btn('고객 검색', 'btn-navy small', attrs='data-pop="#pop-cus"') + btn('신규 고객', 'btn-white small', 'customer_form.html') + '</div>'),
    ('프로젝트명<span class="req">*</span>', inp('ip_name', '한빛교육그룹 홈페이지', 'lg')),
    ('구분', '<div class="chk-group"><label><input type="radio" name="ip_ca" checked> 홈페이지</label><label><input type="radio" name="ip_ca"> 쇼핑몰</label><label><input type="radio" name="ip_ca"> ERP·솔루션</label><label><input type="radio" name="ip_ca"> 앱</label><label><input type="radio" name="ip_ca"> 이전·호스팅만</label><label><input type="radio" name="ip_ca"> 기타</label></div>'),
    ('진행단계', sel(['계약', '기획', '디자인', '퍼블리싱', '개발', '검수', '완료', '보류'], 'md')),
    ('라벨', '<div class="chk-group"><label><input type="checkbox" checked> <span class="plabel" style="color:#fff;background:#1d4ed8">중소성장서비스</span></label><label><input type="checkbox"> <span class="plabel" style="color:#fff;background:#15803d">바우처</span></label><label><input type="checkbox"> <span class="plabel" style="color:#1e2d3b;background:#fde68a">정부지원</span></label><label><input type="checkbox"> <span class="plabel" style="color:#fff;background:#dc2626">긴급</span></label><label><input type="checkbox"> <span class="plabel" style="color:#1e2d3b;background:#e5e7eb">협력사 외주</span></label></div><span class="help">라벨 종류는 프로젝트 설정 > 라벨에서 관리</span>'),
    ('사이트 주소', inp('ip_site', 'https://hanbit.co.kr', 'lg')),
    ('고객 담당자', '<div class="inline">' + inp('ip_charge', '박지영', 'sm', '이름') + inp('ip_hp', '010-1234-5678', 'sm', '휴대전화') + inp('ip_tel', '02-123-4567', 'sm', '일반전화') + inp('ip_email', 'pjy@hanbit.co.kr', 'md', '이메일') + '</div>'),
    ('제작 옵션', '<div class="chk-group"><label><input type="checkbox" checked> 반응형</label><label><input type="checkbox"> 다국어</label><label><input type="checkbox"> 회원제</label><label><input type="checkbox"> 지도 API</label><label><input type="checkbox"> SNS 로그인</label><label><input type="checkbox"> PG 결제</label><label><input type="checkbox"> DB 이전</label><label><input type="checkbox"> 바우처</label></div>'),
    ('견적문의 연결', '<div class="inline">' + inp('ii_no', 'I2026-0188 · 한빛교육 홈페이지 문의', 'lg') + btn('문의 검색', 'btn-white small') + '</div>'),
])
sched = form_table([
    ('계약일', inp(typ='date', cls='sm', val='2026-11-20'), '오픈 예정일', inp(typ='date', cls='sm', val='2027-01-15')),
    ('기획 완료', inp(typ='date', cls='sm', val='2026-11-30'), '디자인 완료', inp(typ='date', cls='sm', val='2026-12-20')),
    ('퍼블리싱 완료', inp(typ='date', cls='sm'), '개발 완료', inp(typ='date', cls='sm')),
    ('검수·수정 기간', '<div class="inline">' + inp(typ='date', cls='sm') + '<span>~</span>' + inp(typ='date', cls='sm') + '</div>', '실제 오픈일', inp(typ='date', cls='sm')),
], col2=True)
price = form_table([
    ('계약금', inp('ip_price_first', '2,640,000', 'sm'), '중도금', inp('ip_price_middle', '2,640,000', 'sm')),
    ('잔금', inp('ip_price_last', '3,520,000', 'sm'), '추가금', inp('ip_price_add', '0', 'sm')),
    ('합계 (VAT별도)', '<b class="fc-main">8,800,000원</b> <span class="fc-gray fs-xs">· VAT 880,000원 · 총 9,680,000원</span>', '부가세', '<div class="chk-group"><label><input type="radio" name="vat" checked> 별도</label><label><input type="radio" name="vat"> 포함</label><label><input type="radio" name="vat"> 면세</label></div>'),
], col2=True)
staff = form_table([
    ('기획', sel(['유양희', '김기태', '묵'], 'sm'), '디자인', sel(['김기태', '유양희', '묵'], 'sm')),
    ('퍼블리싱', sel(['김기태', '묵'], 'sm'), '개발', sel(['묵', '김기태'], 'sm')),
    ('기타', sel(['없음', '외주 A', '외주 B'], 'sm'), '포인트', '<div class="inline">' + inp('', '30', 'sm') + '<span>디자인</span>' + inp('', '20', 'sm') + '<span>퍼블리싱</span></div>'),
], col2=True)
hosting = form_table([
    ('호스팅 사용', '<div class="chk-group"><label><input type="radio" name="ho" checked> 이그리프 호스팅</label><label><input type="radio" name="ho"> 고객 자체</label><label><input type="radio" name="ho"> 없음</label></div>'),
    ('호스팅 상품', '<div class="inline">' + sel(['디딤 2번 서버 · 1G', '디딤 2번 서버 · 3G', '카페24 · 비즈니스', '카페24 · 프리미엄'], 'md') + inp('', '165,000', 'sm') + '<span>원/년</span></div>'),
    ('호스팅 기간', '<div class="inline">' + inp(typ='date', cls='sm', val='2026-12-01') + '<span>~</span>' + inp(typ='date', cls='sm', val='2027-11-30') + '<span>잔여 352일</span></div>'),
    ('FTP', '<div class="inline">' + inp('', 'ftp.hanbit.co.kr', 'md', '호스트') + inp('', 'hanbit', 'sm', '아이디') + inp('', '', 'sm', '비밀번호', 'password') + inp('', '21', 'sm', '포트') + '</div>'),
    ('DB', '<div class="inline">' + inp('', 'localhost', 'md', '호스트') + inp('', 'hanbit', 'sm', '아이디') + inp('', '', 'sm', '비밀번호', 'password') + inp('', 'hanbit_db', 'sm', 'DB명') + '</div>'),
    ('호스팅 메모', '<textarea style="height:60px"></textarea>'),
])
domain = '''\t<table class="table-list">
\t\t<thead><tr><th>#</th><th>도메인</th><th>등록기관</th><th>기관 계정</th><th>시작일</th><th>만료일</th><th>금액(원/년)</th><th></th></tr></thead>
\t\t<tbody>
\t\t<tr><td data-th="#">1</td><td data-th="도메인">''' + inp('', 'hanbit.co.kr', 'md') + '''</td><td data-th="등록기관">''' + sel(['가비아', '후이즈', '카페24', '고객 자체'], 'sm') + '''</td><td data-th="기관 계정"><div class="inline">''' + inp('', 'hanbit', 'sm', '아이디') + inp('', '', 'sm', '비밀번호', 'password') + '''</div></td><td data-th="시작일">''' + inp(typ='date', cls='sm', val='2026-12-01') + '''</td><td data-th="만료일">''' + inp(typ='date', cls='sm', val='2027-11-30') + '''</td><td data-th="금액">''' + inp('', '22,000', 'sm') + '''</td><td>''' + btn('삭제', 'btn-red-line mini') + '''</td></tr>
\t\t<tr><td data-th="#">2</td><td data-th="도메인">''' + inp('', 'hanbit.com', 'md') + '''</td><td data-th="등록기관">''' + sel(['가비아', '후이즈', '카페24', '고객 자체'], 'sm') + '''</td><td data-th="기관 계정"><div class="inline">''' + inp('', '', 'sm', '아이디') + inp('', '', 'sm', '비밀번호', 'password') + '''</div></td><td data-th="시작일">''' + inp(typ='date', cls='sm') + '''</td><td data-th="만료일">''' + inp(typ='date', cls='sm') + '''</td><td data-th="금액">''' + inp('', '', 'sm') + '''</td><td>''' + btn('삭제', 'btn-red-line mini') + '''</td></tr>
\t\t</tbody>
\t</table>
\t<div class="list-btn"><div class="left">''' + btn('+ 도메인 추가', 'btn-white small') + '''</div><div class="right"><span class="fs-xs fc-gray">도메인은 개수 제한 없이 추가됩니다 (기존 3슬롯 → 별도 테이블)</span></div></div>
'''
maint = form_table([
    ('유지보수', '<div class="inline">' + sel(['없음', '월 정액', '연 정액', '건별'], 'sm') + inp('', '1,200,000', 'sm') + '<span>원</span>' + inp(typ='date', cls='sm') + '<span>~</span>' + inp(typ='date', cls='sm') + '</div>'),
    ('SSL', '<div class="inline">' + sel(['없음', 'Let\'s Encrypt(무료)', 'Sectigo DV', 'Sectigo OV'], 'sm') + inp('', '110,000', 'sm') + '<span>원/년</span>' + inp(typ='date', cls='sm') + '<span>~</span>' + inp(typ='date', cls='sm') + '</div>'),
    ('앱', '<div class="inline">' + sel(['없음', '웹뷰 앱(안드로이드)', '웹뷰 앱(iOS)', '둘 다'], 'sm') + inp('', '', 'sm') + '<span>원/년</span>' + inp(typ='date', cls='sm') + '<span>~</span>' + inp(typ='date', cls='sm') + '</div>'),
    ('메모', '<textarea style="height:60px"></textarea>'),
])
tax = form_table([
    ('사업자명', inp('', '한빛교육(주)', 'md'), '사업자번호', inp('', '123-45-67890', 'sm')),
    ('대표자', inp('', '박대표', 'sm'), '업태 / 종목', '<div class="inline">' + inp('', '교육서비스', 'sm') + inp('', '학원', 'sm') + '</div>'),
    ('계산서 담당자', '<div class="inline">' + inp('', '박지영', 'sm') + inp('', '010-1234-5678', 'sm') + '</div>', '계산서 이메일', inp('', 'tax@hanbit.co.kr', 'md')),
    ('주소', '<div class="inline">' + inp('', '06236', 'sm', '우편번호') + btn('주소 검색', 'btn-white small') + '</div><div class="inline mt10">' + inp('', '서울시 강남구 테헤란로 123', 'lg') + inp('', '4층', 'md') + '</div>'),
], col2=True)
memo = form_table([('내부 메모', '<textarea></textarea><span class="help">고객에게 노출되지 않는 내부용 메모입니다.</span>'), ('첨부파일', '<div class="filebox"><input type="text" class="upload-name" readonly placeholder="계약서, 기획서 등"><label class="btn-white" for="f1">파일 선택</label><input type="file" id="f1" multiple></div>')])
body = '<form data-demo>\n' + tabs([
    ('t-basic', '기본정보', basic),
    ('t-sched', '일정', sched),
    ('t-price', '계약금액', price),
    ('t-staff', '담당·포인트', staff),
    ('t-host', '호스팅', hosting),
    ('t-domain', '도메인', domain),
    ('t-maint', '유지보수·SSL·앱', maint),
    ('t-tax', '세금계산서 정보', tax),
    ('t-memo', '메모·파일', memo),
]) + '\t<div class="btn-group">' + btn('목록', 'btn-white', 'project_list.html') + '<button type="submit" class="btn-main">저장</button></div>\n</form>\n'
cus_pop = popup('pop-cus', '고객 검색', search_bar([], '업체명, 사업자번호, 담당자') + table(['업체명', '담당자', '연락처', '프로젝트', ''], [
    ['한빛교육그룹', '박지영', '010-1234-5678', '6', btn('선택', 'btn-main mini')],
    ['ABC산업', '김민수', '010-2222-3333', '3', btn('선택', 'btn-main mini')],
    ['대한학원', '박OO', '010-4444-5555', '1', btn('선택', 'btn-main mini')],
]), foot='<button type="button" class="btn-white" data-pop-close>닫기</button>')
page('project_form.html', '프로젝트 등록', 'project', body, h2_small='P2026-0031 수정', extra_pop=cus_pop)

# ---------------- 프로젝트 상세 ----------------
summary = '''\t<div class="box">
\t\t<div class="view-head">
\t\t\t<div class="inline mb10">''' + badge('홈페이지', 'navy') + badge('디자인', 'blue') + '''<span class="fc-gray fs-xs">P2026-0031 · 등록 2026-11-20 · 유양희</span></div>
\t\t\t<h3>한빛교육그룹 홈페이지 <span class="plabel" style="color:#fff;background:#1d4ed8">중소성장서비스</span> <a href="https://hanbit.co.kr" target="_blank" class="fs-sm fc-main"><i class="fa-regular fa-arrow-up-right-from-square"></i> hanbit.co.kr</a></h3>
\t\t\t<div class="meta"><span><b>고객</b> 한빛교육그룹 (박지영 · 010-1234-5678)</span><span><b>계약금액</b> 8,800,000원 (VAT별도)</span><span><b>오픈예정</b> 2027-01-15</span><span><b>담당</b> 기획 유양희 · 디자인 김기태 · 개발 묵</span></div>
\t\t</div>
\t\t<div class="box-body">''' + steps(['계약', '기획', '디자인', '퍼블리싱', '개발', '검수', '완료'], 2) + '''</div>
\t</div>
'''
info = form_table([
    ('고객사', '<a href="customer_view.html" class="fc-main">한빛교육그룹</a> · 한빛교육(주)', '고객 담당', '박지영 · 010-1234-5678 · pjy@hanbit.co.kr'),
    ('구분', '홈페이지 · 반응형 · 회원제 · 지도 API', '견적문의', '<a href="inquiry_view.html" class="fc-main">I2026-0188</a>'),
    ('계약일', '2026-11-20', '오픈 예정', '2027-01-15 (D-33)'),
    ('계약금', '2,640,000 ' + badge('입금', 'green'), '중도금', '2,640,000 ' + badge('입금', 'green')),
    ('잔금', '3,520,000 ' + badge('미입금', 'red'), '세금계산서', '2건 발행 · <a href="tax_list.html" class="fc-main">보기</a>'),
], col2=True)
svc = table(['서비스', '내용', '기간', '잔여', '금액', '상태', ''], [
    [badge('호스팅', 'navy'), '디딤 2번 · 1G', '2026-12-01 ~ 2027-11-30', '352일', '165,000/년', badge('이용중', 'green'), btn('안내 발송', 'btn-white mini')],
    [badge('도메인', 'blue'), 'hanbit.co.kr (가비아)', '2026-12-01 ~ 2027-11-30', '352일', '22,000/년', badge('이용중', 'green'), btn('안내 발송', 'btn-white mini')],
    [badge('SSL', 'gray'), 'Let\'s Encrypt', '자동 갱신', '-', '0', badge('이용중', 'green'), ''],
    [badge('유지보수', 'orange'), '-', '-', '-', '-', badge('미계약', 'gray'), btn('계약 등록', 'btn-navy mini')],
])
sch = table(['단계', '예정', '완료', '담당', '상태'], [
    ['기획', '2026-11-30', '2026-11-28', '유양희', badge('완료', 'green')],
    ['디자인', '2026-12-20', '-', '김기태', badge('진행중', 'blue')],
    ['퍼블리싱', '2027-01-03', '-', '김기태', badge('대기', 'gray')],
    ['개발', '2027-01-10', '-', '묵', badge('대기', 'gray')],
    ['검수', '2027-01-14', '-', '전체', badge('대기', 'gray')],
])
cmt = '''\t<ul class="comment-list">
\t\t<li><span class="who">김기태<small>디자인</small></span><span>2차 시안 업로드했습니다. 메인 비주얼 2안 중 선택 부탁드립니다. <a href="#" class="fc-main">main_v2.jpg</a></span><span class="date">12-12 17:20</span></li>
\t\t<li><span class="who">유양희<small>기획</small></span><span>고객 요청 : 서브페이지 인사말에 대표 사진 추가. 사진 파일 받으면 전달하겠습니다.</span><span class="date">12-11 10:05</span></li>
\t\t<li><span class="who">박지영<small>고객</small></span><span>1차 시안 확인했습니다. 색상은 조금 더 진하게 가주세요.</span><span class="date">12-08 15:40</span></li>
\t</ul>
\t<form class="comment-write" data-demo><textarea placeholder="코멘트 입력 (고객 마이페이지에 공개할지 선택)"></textarea><div><button type="submit" class="btn-navy block">등록</button><label class="fs-xs mt10 inline"><input type="checkbox"> 고객 공개</label></div></form>
'''
files = table(['파일명', '구분', '용량', '등록자', '등록일', ''], [
    [('계약서_한빛교육_20261120.pdf', 'class="l"'), '계약', '1.2MB', '유양희', '2026-11-20', btn('다운', 'btn-white mini')],
    [('기획안_v3.hwp', 'class="l"'), '기획', '3.4MB', '유양희', '2026-11-28', btn('다운', 'btn-white mini')],
    [('main_v2.jpg', 'class="l"'), '디자인', '2.1MB', '김기태', '2026-12-12', btn('다운', 'btn-white mini')],
])
hist = table(['일시', '구분', '내용', '처리자'], [
    ['12-12 17:20', badge('코멘트', 'gray'), ('2차 시안 업로드', 'class="l"'), '김기태'],
    ['12-10 09:00', badge('단계', 'blue'), ('기획 → 디자인 단계 변경', 'class="l"'), '유양희'],
    ['12-05 14:30', badge('입금', 'green'), ('중도금 2,640,000원 입금 확인', 'class="l"'), '유양희'],
    ['11-20 11:00', badge('등록', 'navy'), ('프로젝트 등록', 'class="l"'), '유양희'],
])
body = summary + tabs([
    ('v-info', '기본정보', info),
    ('v-jobs', '계약 건 (2)', table(['건', '구분', '기간', '계약금액', '단계', '담당', '계산서', ''], [
        ['2', badge('리뉴얼', 'blue'), '2026-11-20 ~ 2027-01-15', ('8,800,000', 'class="r"'), badge('디자인', 'blue'), '김기태', '2 / 3건', btn('상세', 'btn-white mini')],
        ['1', badge('신규 제작', 'navy'), '2021-02-01 ~ 2021-04-30', ('5,500,000', 'class="r"'), badge('완료', 'green'), '유양희', '3 / 3건', btn('상세', 'btn-white mini')],
    ]) + list_btn(btn('+ 건 추가 (리뉴얼·추가 개발·이전)', 'btn-main small'), '<span class="fs-xs fc-gray">프로젝트 = 홈페이지 1개 · 제작·리뉴얼·이전은 "건"으로 쌓임 · 호스팅·도메인·유지보수는 프로젝트에 붙음</span>')),
    ('v-svc', '부가서비스', svc),
    ('v-sch', '일정', sch),
    ('v-cmt', '코멘트 (3)', cmt),
    ('v-file', '파일 (3)', files),
    ('v-hist', '이력', hist),
])
page('project_view.html', '프로젝트 상세', 'project', body, actions=btn('고객 안내 발송', 'btn-white', attrs='data-pop="#pop-send"') + btn('수정', 'btn-navy', 'project_form.html') + btn('목록', 'btn-white', 'project_list.html'),
     extra_pop=popup('pop-send', '고객 안내 발송', form_table([
         ('템플릿', sel(['프로젝트 이용방법 안내', 'FTP 정보 안내', '호스팅 이용안내', '시안 확인 요청', '잔금 입금 안내'], 'md')),
         ('수신자', '<div class="chk-group"><label><input type="checkbox" checked> 박지영 (대표담당)</label><label><input type="checkbox"> 기술담당</label></div>'),
         ('채널', '<div class="chk-group"><label><input type="checkbox" checked> 이메일</label><label><input type="checkbox" checked> 알림톡</label><label><input type="checkbox"> 마이페이지 알림</label></div>'),
         ('내용', '<textarea>[이그리프] 한빛교육그룹 홈페이지 2차 시안이 등록되었습니다. 마이페이지에서 확인해 주세요.</textarea>'),
     ]), foot='<button type="button" class="btn-white" data-pop-close>취소</button><button type="button" class="btn-main">발송</button>'))

# ---------------- 일정표 ----------------
cal = '\t<table class="table-list" style="table-layout:fixed">\n\t\t<thead><tr>' + ''.join(f'<th>{d}</th>' for d in ['일', '월', '화', '수', '목', '금', '토']) + '</tr></thead>\n\t\t<tbody>\n'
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
