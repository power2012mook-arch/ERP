# -*- coding: utf-8 -*-
"""공통 템플릿 헬퍼 (관리자용)"""
import os, re, time

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

FA = ''
ICON_RE = r'<i class="ti ti-([a-z0-9-]+)((?: [a-z0-9-]+)*)"([^>]*)></i>'


def icons(html):
    """<i class="ti ti-x"> → 얇은 선 SVG 스프라이트"""
    return re.sub(ICON_RE, lambda m: f'<svg class="ti ti-{m.group(1)}{m.group(2)}"{m.group(3)}><use href="../assets/icons/sprite.svg#{m.group(1)}"/></svg>', html)

GNB = [
    ('project',     '프로젝트',     'project_list.html'),
    ('sales',       '영업관리',     'inquiry_list.html'),
    ('maintenance', '유지보수',     'as_list.html'),
    ('hosting',     '서버관리',     'hosting_list.html'),
]
GNB2 = [
    ('member',      '회원관리',     'customer_list.html'),
]
GNB3 = [
    ('approval',    '결재',         'approval_list.html'),
    ('business',    '지원사업',     'business_list.html'),
    ('tax',         '장부',         'books_list.html'),
    ('site',        '사이트설정',   'site_default.html'),
    ('config',      '시스템설정',   'config_default.html'),
]

SUBTABS = {
    'project':     [('프로젝트 목록','project_list.html'),('신규등록','project_form.html'),('프로젝트 상세','project_view.html'),('일정표','project_schedule.html'),('진행단계','project_config.html'),('구분','project_config_kind.html'),('라벨','project_config_label.html')],
    'sales':       [('견적문의','inquiry_list.html'),('문의 상세','inquiry_view.html'),('발송 견적서','estimate_list.html'),('견적 설정','inquiry_config.html'),('템플릿','proposal_template.html'),('타겟 업체','proposal_list.html'),('제안서','proposal_doc_list.html'),('홍보 발송','proposal_promo.html'),('포트폴리오','portfolio_list.html'),('회사 정보','company_profile.html'),('영업 통계','proposal_stats.html'),('제안 설정','proposal_config.html')],
    'maintenance': [('요청 (AS·수정)','as_list.html'),('정액 계약','maintenance_list.html'),('정액 계약 상세','maintenance_view.html'),('만료 예정','maintenance_expire.html'),('견적·명세서','maintenance_estimate_list.html'),('요금표','maintenance_price.html'),('유지보수 설정','as_config.html')],
    'hosting':     [('호스팅','hosting_list.html'),('호스팅 상세','hosting_view.html'),('도메인','domain_list.html'),('도메인 상세','domain_view.html'),('SSL','ssl_list.html'),('SSL 상세','ssl_view.html'),('앱','app_list.html'),('앱 상세','app_view.html'),('견적·명세서','service_estimate_list.html'),('만료 안내 발송','hosting_notice.html'),('요금표','hosting_price.html'),('서버 설정','server_list.html'),('호스팅 설정','hosting_config.html'),('백업','backup_list.html')],
    'approval':    [('결재함','approval_list.html'),('기안 작성','approval_form.html'),('기안 보기','approval_view.html'),('양식 관리','approval_template.html'),('결재선 관리','approval_line.html'),('결재 설정','approval_config.html')],
    'member':      [('회원(고객) 목록','customer_list.html'),('회원 등록','customer_form.html'),('회원 상세','customer_view.html'),('협력사','partner_list.html'),('협력사 등록','partner_form.html'),('회원 등급','member_level.html'),('탈퇴·휴면','member_leave.html')],
    'business':    [('지원사업 목록','business_list.html'),('지원사업 등록','business_form.html')],
    'tax':         [('입금 장부','books_list.html'),('입금 대사','deposit_match.html'),('청구 관리','billing_list.html'),('세금계산서 이력','tax_list.html'),('매출 현황','sales_list.html')],
    'site':        [('기본정보','site_default.html'),('메뉴·콘텐츠','site_menu.html'),('게시판 목록','site_board.html')],
    'config':      [],
    'board':       [('공지사항','board_list.html'),('업무규정','board_list.html?ca=rule'),('기획','board_list.html?ca=plan'),('디자인','board_list.html?ca=design'),('퍼블리싱','board_list.html?ca=publishing'),('프로그램','board_list.html?ca=program'),('마케팅','board_list.html?ca=marketing'),('텍스트','board_list.html?ca=text'),('회사자료','board_list.html?ca=company'),('일정','board_list.html?ca=schedule')],
    'my':          [('나의 업무','my_work.html'),('나의 프로젝트','my_project.html'),('나의 메모','my_memo.html'),('나의 일정','my_schedule.html')],
    'dashboard':   [],
}

CONFIG_MENU = [
    ('기본', [('기본설정','config_default.html'),('사업자 관리','config_company.html'),('직원 관리','config_staff.html'),('부서 관리','config_dept.html'),('직급 관리','config_rank.html'),('권한 관리','config_auth.html'),('모듈 설정','config_module.html'),('업종 프리셋','config_industry.html')]),
    ('업무', [('인사·연차 설정','config_personnel.html'),('업무 설정','config_work.html'),('서류 설정','config_doc.html'),('사내게시판 설정','config_board.html')]),
    ('안내', [('안내 발송','notice_send.html'),('안내 템플릿','notice_template.html'),('자동 안내 규칙','notice_auto.html'),('발송 이력','notice_log.html')]),
    ('연동', [('팝빌 (계산서·알림톡·SMS)','config_tax.html'),('메일 설정','config_sms.html'),('결제 설정','config_pay.html'),('SSL (유서트 API)','config_ssl.html'),('소셜 로그인','config_social.html'),('AI API','config_ai.html'),('공공데이터 API','config_public.html')]),
    ('시스템', [('보안·파일','config_security.html'),('ERP 자체 백업','config_backup.html'),('변경 이력·로그','config_log.html'),('시스템 정보','config_system.html')]),
]


VER = time.strftime('%Y%m%d%H%M')


def head(title, css='admin'):
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title} - 이지워크 ERP</title>
{FA}
<link rel="stylesheet" href="../assets/css/reset.css?v={VER}">
<link rel="stylesheet" href="../assets/css/common.css?v={VER}">
<link rel="stylesheet" href="../assets/css/layout.css?v={VER}">
<link rel="stylesheet" href="../assets/css/module.css?v={VER}">
</head>
<body>
'''


def header(active):
    lis = []
    for key, name, href in GNB:
        on = ' class="on"' if key == active else ''
        lis.append(f'\t\t<li{on}><a href="{href}">{name}</a></li>')
    for grp in (GNB2, GNB3):
        lis.append('\t\t<li class="sep"></li>')
        for key, name, href in grp:
            on = ' class="on"' if key == active else ''
            lis.append(f'\t\t<li{on}><a href="{href}">{name}</a></li>')
    gnb = '\n'.join(lis)
    return f'''<!-- #header : 로고 | 사업별 모듈 메뉴 + 설정 | 알림·커뮤니티·게시판·프로필 -->
<header id="header">
	<a href="index.html" class="logo">EasyWork<span>이지워크 ERP</span></a>
	<ul class="gnb">
{gnb}
	</ul>
	<div class="gsearch">
		<button type="button" class="gs-btn" title="통합검색 ( / )"><i class="ti ti-search"></i></button>
		<form data-demo><i class="ti ti-search"></i><input type="text" id="gsearch" placeholder="업체명, 도메인, 전화번호, 프로젝트, 문서번호" autocomplete="off"></form>
		<div class="gs-result">
			<div class="gs-head"><span>"한빛" 검색 결과 <b>9</b>건</span><span class="fc-gray">↑↓ 이동 · Enter 열기 · Esc 닫기</span></div>
			<div class="gs-grp"><h4>프로젝트 <small>2</small></h4><ul>
				<li><a href="project_view.html"><i class="ti ti-folder"></i><b>한빛교육그룹 홈페이지</b><span>P2026-0031 · hanbit.co.kr · 디자인 단계 · 담당 유양희</span></a></li>
				<li><a href="project_view.html"><i class="ti ti-folder"></i><b>한빛교육그룹 입학상담 앱</b><span>P2024-0102 · 완료</span></a></li>
			</ul></div>
			<div class="gs-grp"><h4>회원·사업자 <small>1</small></h4><ul>
				<li><a href="customer_view.html"><i class="ti ti-building"></i><b>한빛교육그룹 (주)</b><span>박지영 · 010-1234-5678 · pjy@hanbit.co.kr · 유지보수 정액 계약중</span></a></li>
			</ul></div>
			<div class="gs-grp"><h4>서버·도메인 <small>2</small></h4><ul>
				<li><a href="hosting_list.html"><i class="ti ti-server"></i><b>hanbit.co.kr</b><span>디딤 2번 · 호스팅 1G · 2027-11-30 만료</span></a></li>
				<li><a href="domain_list.html"><i class="ti ti-world"></i><b>hanbit.co.kr</b><span>도메인 · 이지워크 대행 · 2027-11-30 만료</span></a></li>
			</ul></div>
			<div class="gs-grp"><h4>요청·문의·문서 <small>4</small></h4><ul>
				<li><a href="as_view.html"><i class="ti ti-tool"></i><b>한빛교육 메인 배너 교체</b><span>R2026-0412 · 처리중 · 김기태</span></a></li>
				<li><a href="inquiry_view.html"><i class="ti ti-mail"></i><b>한빛교육그룹 홈페이지 문의</b><span>I2026-0188 · 프로젝트 전환</span></a></li>
				<li><a href="estimate_form.html"><i class="ti ti-file-text"></i><b>한빛교육그룹 홈페이지 견적서</b><span>E2026-0085 · 8,800,000 · 계약</span></a></li>
				<li><a href="approval_view.html"><i class="ti ti-rubber-stamp"></i><b>한빛교육 외주 디자인비 지출 결의</b><span>결재 대기</span></a></li>
			</ul></div>
			<div class="gs-foot"><span>바로가기 :</span><a href="project_form.html">+ 프로젝트 등록</a><a href="customer_form.html">+ 회원 등록</a><a href="as_form.html">+ 요청 등록</a><a href="service_estimate_form.html">+ 견적서</a></div>
		</div>
	</div>
	<ul class="util">
		<li><button type="button" data-help-toggle title="입력 도움말 보기/숨기기"><i class="ti ti-help-circle"></i></button></li>
		<li class="hover"><button type="button" data-dropdown><i class="ti ti-bell"></i><span class="badge-cnt">5</span></button>
			<div class="dropdown">
				<div class="dd-tit">알림 5건</div>
				<a href="as_view.html"><b>AS요청</b> 대한학원 게시판 첨부 오류 <small class="fc-gray">10분 전</small></a>
				<a href="project_view.html"><b>결재</b> 한빛교육 2차 시안 승인 요청</a>
				<a href="hosting_list.html"><b>만료</b> abc-academy.co.kr 도메인 7일 전</a>
				<a href="books_list.html"><b>입금</b> 3,300,000원 미분류 입금</a>
				<div class="divider"></div>
				<a href="my_work.html">알림 전체보기</a>
			</div>
		</li>
		<li class="hover"><button type="button" data-dropdown><i class="ti ti-messages"></i><span>게시판</span></button>
			<div class="dropdown">
				<div class="dd-tit">사내 게시판</div>
				<a href="board_list.html">공지사항</a>
				<a href="board_list.html?ca=rule">업무규정</a>
				<a href="board_list.html?ca=schedule">회사 일정</a>
				<a href="board_list.html?ca=company">회사자료</a>
				<div class="divider"></div>
				<div class="dd-tit">업무 자료실</div>
				<a href="board_list.html?ca=plan">기획</a>
				<a href="board_list.html?ca=design">디자인</a>
				<a href="board_list.html?ca=publishing">퍼블리싱</a>
				<a href="board_list.html?ca=program">프로그램</a>
				<a href="board_list.html?ca=marketing">마케팅</a>
				<a href="board_list.html?ca=text">텍스트</a>
			</div>
		</li>
		<li class="hover"><button type="button" class="profile" data-dropdown><img src="../assets/img/user.svg" alt=""><span>김기태</span></button>
			<div class="dropdown">
				<a href="my_work.html">나의 업무</a>
				<a href="my_commute.html">출퇴근 · 연차</a>
				<a href="#" data-pop="#pop-fav">즐겨찾기 편집</a>
				<a href="#" data-pop="#pop-widget">패널 · 위젯 설정</a>
				<div class="divider"></div>
				<a href="my_info.html">내 정보 수정</a>
				<a href="login.html">로그아웃</a>
			</div>
		</li>
		<li><button type="button" data-pop="#pop-widget" title="패널·위젯 설정"><i class="ti ti-settings"></i></button></li>
	</ul>
	<button type="button" class="m-toggle"><i></i></button>
</header>
'''


LPANEL = '''<!-- #lpanel : 모듈 메뉴 (모듈 페이지에서만) -->
<aside id="lpanel">
</aside>
'''

RPANEL = '''<!-- #rpanel : 개인 패널 (우) -->
<aside id="rpanel">
	<div class="widget" data-widget="my-project">
		<div class="widget-tit">나의 프로젝트</div>
		<div class="widget-con">
			<ul class="item-list">
				<li class="on"><a href="project_view.html">한빛교육그룹 홈페이지<small>디자인</small></a></li>
				<li><a href="project_view.html">ABC산업 리뉴얼<small>개발</small></a></li>
				<li><a href="project_view.html">새하늘병원<small>퍼블리싱</small></a></li>
				<li><a href="project_view.html">국립예술단체연합회<small>기획</small></a></li>
				<li><a href="project_view.html">호랑이굴 엔터테인먼트<small>디자인</small></a></li>
			</ul>
		</div>
	</div>
	<div class="widget" data-widget="my-maintenance">
		<div class="widget-tit">나의 유지보수</div>
		<div class="widget-con">
			<ul class="item-list">
				<li><a href="as_view.html">대한학원 첨부파일 오류<span class="d-day">D-1</span></a></li>
				<li><a href="as_view.html">케미코 메인 문구 수정<span class="d-day">D-3</span></a></li>
				<li><a href="as_view.html">넥스필 제품페이지 추가<small>작업중</small></a></li>
			</ul>
		</div>
	</div>
	<div class="widget" data-widget="my-work">
		<div class="widget-tit">나의 업무</div>
		<div class="widget-con">
			<ul class="item-list">
				<li><a href="my_work.html">결재 대기<b class="fc-red">2</b></a></li>
				<li><a href="my_work.html">배정된 요청<b class="fc-main">4</b></a></li>
				<li><a href="my_work.html">오늘 일정<b>3</b></a></li>
			</ul>
		</div>
	</div>
	<div class="widget" data-widget="favorite">
		<div class="widget-tit">즐겨찾기 <a href="#" data-pop="#pop-fav">편집</a></div>
		<div class="widget-con">
			<div class="fav-list" id="fav-list"></div>
		</div>
	</div>
	<div class="widget" data-widget="memo">
		<div class="widget-tit">메모</div>
		<div class="widget-con">
			<div class="memo-write"><input type="text" id="memo-input" placeholder="메모 입력 후 Enter"><button type="button" class="btn-navy small" data-memo-add>추가</button></div>
			<ul class="memo-list" id="memo-list"></ul>
		</div>
	</div>
	<div class="widget" data-widget="schedule">
		<div class="widget-tit">오늘 일정</div>
		<div class="widget-con">
			<ul class="sch-list">
				<li><b>10:00</b><span>한빛교육 2차 시안 미팅</span></li>
				<li><b>14:00</b><span>국립예술연합회 유지보수 계약</span></li>
				<li><b>17:00</b><span>주간 업무 회의</span></li>
			</ul>
		</div>
	</div>
</aside>
'''

POP_FAV = '''<!-- 즐겨찾기 편집 팝업 (개인별 저장) -->
<div class="pop" id="pop-fav">
	<div class="pop-bg"></div>
	<div class="pop-box">
		<div class="pop-head"><h3>즐겨찾기 편집</h3><button type="button" class="pop-close">&times;</button></div>
		<div class="pop-body">
			<p class="notice-box info mb20">우측 패널 "즐겨찾기" 버튼을 직접 구성합니다. 메뉴에서 고르거나 현재 화면을 바로 추가하고, 이름을 바꾸고, 드래그로 순서를 바꿀 수 있습니다.</p>
			<table class="list-table" id="fav-edit">
				<thead><tr><th style="width:30px"></th><th style="width:40px">아이콘</th><th style="width:160px">이름</th><th>주소</th><th style="width:60px"></th></tr></thead>
				<tbody></tbody>
			</table>
			<div class="list-btn"><div class="left">
				<select class="md" id="fav-menu"><option value="">메뉴에서 추가…</option></select>
				<button type="button" class="btn-white small" data-fav-add-menu>추가</button>
				<button type="button" class="btn-white small" data-fav-add-current>+ 현재 화면</button>
			</div><div class="right"><span class="fs-xs fc-gray">최대 12개 · 아이콘은 Tabler 클래스명 (ti-xxx · tabler.io/icons)</span></div></div>
		</div>
		<div class="pop-foot"><button type="button" class="btn-white" data-pop-close>닫기</button><button type="button" class="btn-main" data-fav-save>저장</button></div>
	</div>
</div>
'''
POP_WIDGET = '''<!-- 패널·위젯 설정 팝업 (개인별 저장) -->
<div class="pop" id="pop-widget">
	<div class="pop-bg"></div>
	<div class="pop-box">
		<div class="pop-head"><h3>패널 · 위젯 설정</h3><button type="button" class="pop-close">&times;</button></div>
		<div class="pop-body">
			<p class="notice-box info mb20">좌·우 패널과 위젯은 직원별로 저장됩니다. 체크하면 바로 반영됩니다. 순서·좌우 이동은 패널의 위젯 제목 옆 ▲▼⇄ 버튼 또는 드래그.</p>
			<div class="widget-opt">
				<div class="opt-col">
					<h4><label><input type="checkbox" name="use_rpanel" checked> 우측 패널 사용</label></h4>
					<h4>나의 현황</h4>
					<label><input type="checkbox" data-widget-id="my-project" checked> 나의 프로젝트 <i class="ti ti-grip-vertical"></i></label>
					<label><input type="checkbox" data-widget-id="my-maintenance" checked> 나의 유지보수 <i class="ti ti-grip-vertical"></i></label>
					<label><input type="checkbox" data-widget-id="my-work" checked> 나의 업무 <i class="ti ti-grip-vertical"></i></label>
				</div>
				<div class="opt-col">
					<h4>개인 도구</h4>
					<label><input type="checkbox" data-widget-id="favorite" checked> 즐겨찾기 <i class="ti ti-grip-vertical"></i></label>
					<label><input type="checkbox" data-widget-id="memo" checked> 메모 <i class="ti ti-grip-vertical"></i></label>
					<label><input type="checkbox" data-widget-id="schedule" checked> 일정 <i class="ti ti-grip-vertical"></i></label>
				</div>
			</div>
		</div>
	</div>
</div>
'''

FOOT = f'''<script src="../assets/js/ui.js?v={VER}"></script>
</body>
</html>
'''


MODULE_ICON = {'project':'ti-folder','sales':'ti-send','maintenance':'ti-tool','hosting':'ti-server','member':'ti-users','notice':'ti-bell','approval':'ti-rubber-stamp','business':'ti-building-bank','tax':'ti-wallet','site':'ti-world','config':'ti-settings','board':'ti-clipboard-text','my':'ti-user'}
PARENT = {'as_view.html': 'as_list.html', 'as_form.html': 'as_list.html', 'estimate_form.html': 'estimate_list.html', 'billing_form.html': 'billing_list.html', 'tax_form.html': 'books_list.html', 'service_estimate_form.html': 'service_estimate_list.html', 'proposal_doc_form.html': 'proposal_doc_list.html', 'proposal_report.html': 'proposal_doc_list.html', 'proposal_form.html': 'proposal_list.html', 'site_board_form.html': 'site_board.html', 'project_form.html': 'project_list.html', 'project_view.html': 'project_list.html', 'inquiry_view.html': 'inquiry_list.html', 'customer_form.html': 'customer_list.html', 'customer_view.html': 'customer_list.html', 'business_form.html': 'business_list.html', 'partner_form.html': 'partner_list.html', 'approval_form.html': 'approval_list.html', 'approval_view.html': 'approval_list.html', 'config_company_form.html': 'config_company.html', 'config_board_form.html': 'config_board.html'}


SITE_MENU = [
    ('기본정보', [('기본정보','site_default.html'),('지점·연락처','site_branch.html'),('운영시간·휴무일','site_hours.html'),('이용약관','site_terms.html'),('개인정보처리방침','site_privacy.html'),('이메일수집거부','site_email.html'),('다국어','site_lang.html'),('SEO','site_seo.html'),('스팸·차단','site_spam.html')]),
    ('디자인관리', [('로고·파비콘','site_logo.html'),('배너','site_banner.html'),('팝업','site_popup.html')]),
    ('메뉴·콘텐츠', [('메뉴·콘텐츠','site_menu.html'),('게시판 목록','site_board.html')]),
]


MENU_GROUPS = {
    'project':     [('프로젝트', ['프로젝트 목록']), ('일정표', ['일정표']), ('설정', ['진행단계', '구분', '라벨'])],
    'sales':       [('견적', ['견적문의', '발송 견적서']), ('제안', ['타겟 업체', '제안서', '홍보 발송']), ('자료', ['템플릿', '포트폴리오', '회사 정보']), ('통계', ['영업 통계']), ('설정', ['견적 설정', '제안 설정'])],
    'maintenance': [('유지보수', ['요청 (AS·수정)', '정액 계약', '만료 예정']), ('견적', ['견적·명세서']), ('설정', ['요금표', '유지보수 설정'])],
    'hosting':     [('서버관리', ['호스팅', '도메인', 'SSL', '앱']), ('백업', ['백업']), ('견적', ['견적·명세서']), ('안내', ['만료 안내 발송']), ('설정', ['요금표', '서버 설정', '호스팅 설정'])],
    'approval':    [('결재', ['결재함']), ('설정', ['양식 관리', '결재선 관리', '결재 설정'])],
    'member':      [('회원', ['회원(고객) 목록']), ('협력사', ['협력사']), ('설정', ['회원 등급', '탈퇴·휴면'])],
    'business':    [('지원사업', ['지원사업 목록'])],
    'tax':         [('장부', ['입금 장부', '입금 대사', '청구 관리']), ('계산서·매출', ['세금계산서 이력', '매출 현황'])],
    'board':       [('사내 게시판', ['공지사항', '업무규정', '회사자료', '일정']), ('업무 자료실', ['기획', '디자인', '퍼블리싱', '프로그램', '마케팅', '텍스트'])],
    'my':          [('나의 업무', ['나의 업무', '나의 프로젝트', '나의 메모', '나의 일정'])],
}


def _menu_items(active):
    """[(그룹명 or None, [(name, href)])]"""
    if active == 'config':
        return CONFIG_MENU
    if active == 'site':
        return SITE_MENU
    if active in MENU_GROUPS:
        href = dict(SUBTABS.get(active, []))
        return [(g, [(n, href[n]) for n in names if n in href]) for g, names in MENU_GROUPS[active]]
    items = [(n, h) for n, h in SUBTABS.get(active, []) if not (h.split('?')[0].endswith('_form.html') or h.split('?')[0].endswith('_view.html') or re.search(r'등록|상세|작성|보기', n))]
    return [(None, items)] if items else []


def subtab(active, current_file):
    """모듈 하위 메뉴 → 좌측 패널 .lmenu"""
    groups = _menu_items(active)
    if not groups:
        return ''
    title = dict((k, n) for k, n, h in GNB + GNB2 + GNB3).get(active, {'board': '사내 게시판', 'my': '나의 업무'}.get(active, ''))
    cur = PARENT.get(current_file, current_file)
    out = f'\t<div class="lmenu">\n\t\t<h2><i class="ti {MODULE_ICON.get(active, "ti-folder")} bold"></i>{title}</h2>\n'
    for grp, items in groups:
        if grp:
            out += f'\t\t<b>{grp}</b>\n'
        out += '\t\t<ul>\n'
        for name, href in items:
            on = ' class="on"' if href == cur else ''
            out += f'\t\t\t<li{on}><a href="{href}">{name}</a></li>\n'
        out += '\t\t</ul>\n'
    return out + '\t</div>\n'


def lpanel(active, current_file):
    menu = subtab(active, current_file)
    if not menu:
        return ''
    return LPANEL.replace('<aside id="lpanel">\n', '<aside id="lpanel">\n' + menu)


POP_CMT_TPL = """<div class="pop" id="pop-cmt-tpl">
	<div class="pop-bg"></div>
	<div class="pop-box">
		<div class="pop-head"><h3>자주 쓰는 메시지</h3><button type="button" class="pop-close">&times;</button></div>
		<div class="pop-body nopad">
			<div class="search-bar"><select class="sm"><option>모듈 전체</option><option>공통</option><option>프로젝트</option><option>영업관리</option><option>유지보수</option><option>서버관리</option><option>회원관리</option><option>장부</option></select><input type="text" class="grow" placeholder="메시지 검색"><button type="button" class="btn-navy">검색</button></div>
			<ul class="tpl-list">
				<li data-tpl="1차 시안을 업로드했습니다. 마이페이지에서 확인 후 의견 남겨주세요."><b>시안 확인 요청</b><span>1차 시안을 업로드했습니다. 마이페이지에서 확인 후 의견 남겨주세요.</span><button type="button" class="btn-main small">선택</button></li>
				<li data-tpl="원고(회사소개·제품 사진·연혁)를 마이페이지 파일함에 올려주시면 작업을 이어가겠습니다."><b>원고 요청</b><span>원고(회사소개·제품 사진·연혁)를 마이페이지 파일함에 올려주시면 작업을 이어가겠습니다.</span><button type="button" class="btn-main small">선택</button></li>
				<li data-tpl="개발이 완료되어 검수를 요청드립니다. 테스트 주소에서 확인 후 수정사항을 남겨주세요."><b>검수 요청</b><span>개발이 완료되어 검수를 요청드립니다. 테스트 주소에서 확인 후 수정사항을 남겨주세요.</span><button type="button" class="btn-main small">선택</button></li>
				<li data-tpl="홈페이지가 오픈되었습니다. 관리자 계정 정보는 이메일로 발송했습니다."><b>오픈 안내</b><span>홈페이지가 오픈되었습니다. 관리자 계정 정보는 이메일로 발송했습니다.</span><button type="button" class="btn-main small">선택</button></li>
				<li data-tpl="잔금 입금 계좌를 안내드립니다. 입금 확인 후 세금계산서를 발행해 드립니다."><b>잔금 입금 안내</b><span>잔금 입금 계좌를 안내드립니다. 입금 확인 후 세금계산서를 발행해 드립니다.</span><button type="button" class="btn-main small">선택</button></li>
				<li data-tpl="요청하신 수정 작업이 완료되었습니다. 확인 부탁드립니다."><b>수정 완료 안내</b><span>요청하신 수정 작업이 완료되었습니다. 확인 부탁드립니다.</span><button type="button" class="btn-main small">선택</button></li>
			</ul>
		</div>
		<div class="pop-foot"><button type="button" class="btn-white" data-tpl-save><i class="ti ti-device-floppy"></i> 지금 입력한 내용을 메시지로 저장</button><a href="notice_template.html" class="btn-white">메시지 관리</a><button type="button" class="btn-navy" data-pop-close>닫기</button></div>
	</div>
</div>
"""

COMMENT_BOX = """	<div class="comment-box" data-comment-box>
		<div class="comment-top"><button type="button" class="btn-white small" data-pop="#pop-cmt-tpl"><i class="ti ti-message-plus"></i> 자주 쓰는 메시지</button><span class="fs-xs fc-gray" data-comment-count>0 바이트 · SMS 90바이트 초과 시 LMS</span></div>
		<div class="comment-drop" data-comment-drop>
			<textarea placeholder="코멘트 입력 — 이미지·파일은 여기로 드래그하거나 붙여넣기 (Ctrl+V)"></textarea>
			<ul class="comment-files" data-comment-files></ul>
			<label class="comment-attach"><i class="ti ti-paperclip"></i> 파일 선택<input type="file" multiple hidden data-comment-input></label>
		</div>
		<div class="comment-btns">
			<button type="button" class="btn-navy" data-comment-send="mail"><i class="ti ti-mail"></i> 코멘트 + 이메일</button>
			<button type="button" class="btn-navy" data-comment-send="talk"><i class="ti ti-message-circle"></i> 코멘트 + 알림톡</button>
			<button type="button" class="btn-navy" data-comment-send="sms"><i class="ti ti-device-mobile-message"></i> 코멘트 + SMS</button>
			<button type="button" class="btn-main" data-comment-send="open"><i class="ti ti-send"></i> 코멘트</button>
			<button type="button" class="btn-white" data-comment-send="private"><i class="ti ti-lock"></i> 비공개 (직원만)</button>
		</div>
		<p class="comment-note fs-xs fc-gray">코멘트 = 고객 마이페이지 공개 · "+ 이메일/알림톡/SMS"는 같은 내용을 그 채널로도 발송 · 비공개는 직원만 봄 · 수신자는 이 건의 고객 담당자</p>
	</div>
"""

def page(filename, title, active, body, h2=None, h2_small='', actions='', extra_pop='', no_subtab=False):
    h2 = h2 or title
    body = re.sub(r'<form class="comment-write" data-demo>.*?</form>', COMMENT_BOX.replace('\\', '\\\\'), body, flags=re.S)
    # 목록 하단의 등록·추가 버튼(btn-main) → 제목 우측으로 이동
    def _lift(m):
        nonlocal actions
        left, right = m.group(1), m.group(2)
        for a in re.findall(r'<(?:a|button)\b[^>]*class="btn-[^"]*"[^>]*>[^<]*(?:등록|추가|작성|신규)[^<]*</(?:a|button)>', left + right):
            left = left.replace(a, ''); right = right.replace(a, '')
            a = re.sub(r'class="btn-[a-z-]*[^"]*"', 'class="btn-main"', a).replace('>+ ', '>')
            hm = re.search(r'href="([^"]*)"', a); href = hm.group(1) if hm else ''
            if a.split('>', 1)[1] not in actions and (href in ('', '#') or f'href="{href}"' not in actions): actions += a
        # 설명문(회색 작은 글씨) → ※ 주석 블록으로 분리 (좌측정렬·들여쓰기)
        notes = ''
        for sp in re.findall(r'<span class="fs-xs fc-gray[^"]*">.*?</span>', left + right, flags=re.S):
            left = left.replace(sp, ''); right = right.replace(sp, '')
            txt = re.sub(r'^<span[^>]*>|</span>$', '', sp).strip()
            if re.sub(r'[\s|·\-]', '', txt): notes += '\t\t<p class="note">' + txt + '</p>\n'
        out = ''
        if left.strip() or right.strip():
            out = f'\t\t<div class="list-btn"><div class="left">{left}</div><div class="right">{right}</div></div>\n'
        return out + notes
    _cut = body.find('<div class="tab-con')  # 탭 안의 버튼은 제목으로 올리지 않음
    if filename.endswith('_form.html') or filename.endswith('_view.html'): _cut = 0  # 등록·상세 페이지의 섹션 안 버튼도 그대로
    _head, _tail = (body, '') if _cut < 0 else (body[:_cut], body[_cut:])
    body = re.sub(r'[ \t]*<div class="list-btn"><div class="left">(.*?)</div><div class="right">(.*?)</div></div>\n', _lift, _head, flags=re.S) + _tail
    # 하단 버튼줄 + 페이징 → 한 줄 (.list-foot : 좌 버튼 | 가운데 페이징 | 우 버튼)
    def _foot(m):
        return (f'\t\t<div class="list-foot"><div class="left">{m.group(1)}</div>{m.group(3)}<div class="right">{m.group(2)}</div></div>\n')
    body = re.sub(r'\t\t<div class="list-btn"><div class="left">(.*?)</div><div class="right">(.*?)</div></div>\n((?:\t\t<p class="note">.*?</p>\n)*)(\t\t<div class="list-paging">.*?</div>\n)', lambda m: _foot(type('M', (), {'group': lambda self, i: {1: m.group(1), 2: m.group(2), 3: m.group(4)}[i]})()) + m.group(3), body, flags=re.S)
    # 등록·수정(_form) 페이지 : 탭 없이 섹션 전부 펼침 (한 번에 보고 입력)
    if filename.endswith('_form.html'):
        def _flatform(m):
            tabs_ = re.findall(r'<!--tab:([^:]+):([^>]*)-->\t<div class="tab-con(?: on)?" id="[^"]+">\n(.*?)\t</div>\n<!--/tab-->', m.group(1), flags=re.S)
            return ''.join(f'\t<div class="box">\n\t\t<div class="box-head"><h3>{nm}</h3><div class="inline"></div></div>\n\t\t<div class="box-body nopad">\n{con}\t\t</div>\n\t</div>\n' for tid, nm, con in tabs_)
        body = re.sub(r'<!--tabs-->(.*?)<!--/tabs-->', _flatform, body, flags=re.S)
        body = body.replace('<div class="form-tab">\n', '').replace('</div>\n\t<div class="form-btn">', '\t<div class="form-btn">') if 'class="form-tab"' in body else body
    body = re.sub(r'<!--/?tabs?[^>]*-->', '', body)
    # 상세·폼 페이지 : 코멘트가 있으면 좌(정보) / 우(코멘트) 2단
    if 'data-comment-box' in body:
        side = ''
        # A) 탭 안의 코멘트 → 탭 제거하고 우측으로
        m = re.search(r'\t<div class="tab-con" id="([a-z0-9-]*cmt)">\n(.*?)\n\t</div>\n(?=\t<div class="tab-con|\t</div>)', body, flags=re.S)
        if m:
            side = m.group(2); body = body.replace(m.group(0), '', 1)
            body = re.sub(r'\t\t<li[^>]*><a href="#" data-tab="#' + m.group(1) + r'">[^<]*</a></li>\n', '', body)
            side = re.sub(r'<div class="search-bar"[^>]*>.*?</div>\n', '', side, count=1, flags=re.S)
        else:
            # B) 박스 하나가 통째로 코멘트 (box-head + box-body 안에 data-comment-box)
            bm = re.search(r'\t<div class="box">\n\t\t<div class="box-head">[^\n]*\n\t\t<div class="box-body[^"]*">\n((?:(?!\t<div class="box">\n).)*?data-comment-box.*?)\t\t</div>\n\t</div>\n', body, flags=re.S)
            if bm:
                side = bm.group(1); body = body.replace(bm.group(0), '', 1)
        if side:
            # 입력창을 위로, 목록을 아래로
            cm = re.search(r'\t<div class="comment-box" data-comment-box>.*?\n\t</div>\n', side, flags=re.S)
            if cm:
                side = cm.group(0) + side.replace(cm.group(0), '', 1)
            side = side.replace('\t<div class="comment-box"', '\t<div class="comment-box top"', 1)
            body = ('\t<div class="view-layout">\n\t<div class="view-main">\n' + body + '\t</div>\n'
                    '\t<aside class="view-side">\n\t<div class="box"><div class="box-head"><h3>코멘트</h3><div class="opt-menu"><button type="button" class="opt-btn" data-opt-toggle title="표시 옵션"><i class="ti ti-dots-vertical"></i></button><div class="opt-layer"><label><span>고객 코멘트</span><span class="switch"><input type="checkbox" checked data-cmt-filter="cus"><i></i></span></label><label><span>직원 코멘트</span><span class="switch"><input type="checkbox" checked data-cmt-filter="staff"><i></i></span></label><label><span>비공개</span><span class="switch"><input type="checkbox" checked data-cmt-filter="private"><i></i></span></label><label><span>시스템 알림</span><span class="switch"><input type="checkbox" checked data-cmt-filter="sys"><i></i></span></label></div></div></div><div class="box-body nopad">\n' + side + '\t</div></div>\n\t</aside>\n\t</div>\n')
    # 통계 타일은 대시보드에서만
    if active != 'dashboard':
        body = re.sub(r'\t<div class="stat-grid[^"]*">\n.*?\t</div>\n', '', body, flags=re.S)
    # box-head : 박스가 1개뿐이고 우측 버튼이 없으면 페이지 제목과 중복 → 제거
    heads = re.findall(r'\t\t<div class="box-head">.*?</div>\n', body)
    if len(heads) == 1 and '<div class="inline"></div>' in heads[0]:
        body = body.replace(heads[0], '', 1)
    sub = '' if no_subtab else subtab(active, filename)
    html = head(title) + header(active)
    html += '<div id="container">\n' + lpanel(active, filename)
    html += '<!-- #content : 본문 -->\n<main id="content">\n'
    ph = 'page-head sticky' if ('view-layout' in body or filename.endswith('_view.html')) else 'page-head'
    html += f'\t<div class="{ph}"><h2>{h2}<small>{h2_small}</small></h2><div class="actions">{actions}</div></div>\n'
    html += body
    if 'data-comment-box' in body: extra_pop += POP_CMT_TPL
    html += '</main>\n' + RPANEL + '</div>\n' + POP_WIDGET + POP_FAV + extra_pop + FOOT
    html = icons(html)
    with open(os.path.join(OUT, 'admin', filename), 'w', encoding='utf-8') as f:
        f.write(html)
    print('  admin/' + filename)


# ---------------- 조각 생성 헬퍼 ----------------

def table(headers, rows, check=False, cls='list-table'):
    """headers: [str|(str,attrs)] rows: [[cell|(cell,attrs)]] - td에 data-th 자동"""
    th = ''
    names = []
    if check:
        th += '\t\t\t<th style="width:36px"><input type="checkbox" data-chk-all="chk"></th>\n'
    # 주요 제목 열(첫 행에서 class="l" 인 첫 번째 칸) → th.grow (가변), 나머지는 내용 폭 고정
    grow = -1; lcols = set()
    for r in rows:
        cells = r['cells'] if isinstance(r, dict) else r
        for i, c in enumerate(cells):
            if isinstance(c, tuple) and 'class="l"' in c[1]:
                lcols.add(i)
                if grow < 0: grow = i
    if grow < 0:  # 좌측정렬 칸이 없으면 제목 성격의 머리글을 가변 열로
        for i, h in enumerate(headers):
            nm = h[0] if isinstance(h, tuple) else h
            if re.search(r'명$|이름|제목|업체|내용|항목|메뉴|도메인|파일|설명|결재자|품명|품목|문서|작업|명칭|회원|사이트|대상|수신|종류|업종|요일|근속|서버|결과', nm) and not re.search(r'아이디|번호|수$|율$', nm):
                grow = i; break
    if grow < 0:  # 그래도 없으면 비고·순서·# 제외하고 머리글이 가장 긴 열
        cand = [(len(h[0] if isinstance(h, tuple) else h), i) for i, h in enumerate(headers) if (h[0] if isinstance(h, tuple) else h) not in ('', '비고', '순서', '#')]
        if cand: grow = max(cand)[1]
    for i, h in enumerate(headers):
        name = h[0] if isinstance(h, tuple) else h
        attrs = (' ' + h[1]) if isinstance(h, tuple) else ''
        if name == '':
            name = '비고'; attrs += ' data-nosort'
        if i == grow:
            attrs += ' class="grow"'
        elif i in lcols:
            attrs += ' class="fit"'
        th += f'\t\t\t<th{attrs}>{name}</th>\n'; names.append(name)
    tr = ''
    for r in rows:
        attrs = ''
        if isinstance(r, dict):
            attrs = ' ' + r.get('attrs', ''); r = r['cells']
        if 'data-href' not in attrs:
            hm = re.search(r'<a href="([^"#]+\.html)" class="tit"', ''.join(c[0] if isinstance(c, tuple) else str(c) for c in r))
            if hm: attrs += f' data-href="{hm.group(1)}"'
        tr += f'\t\t<tr{attrs}>\n'
        if check:
            tr += '\t\t\t<td class="chk-cell"><input type="checkbox" name="chk"></td>\n'
        for i, c in enumerate(r):
            name = names[i] if i < len(names) else ''
            if isinstance(c, tuple):
                a = c[1]
                if i == grow and 'class=' not in a: a += ' class="l"'
                tr += f'\t\t\t<td data-th="{name}" {a}>{c[0]}</td>\n'
            elif i == grow:
                tr += f'\t\t\t<td data-th="{name}" class="l">{c}</td>\n'
            else:
                tr += f'\t\t\t<td data-th="{name}">{c}</td>\n'
        tr += '\t\t</tr>\n'
    return f'\t<table class="{cls}">\n\t\t<thead><tr>\n{th}\t\t</tr></thead>\n\t\t<tbody>\n{tr}\t\t</tbody>\n\t</table>\n'


def form_table(rows, col2=False):
    """rows: [(label, html)] or [(l1,h1,l2,h2)] for col2"""
    cls = 'form-table col2' if col2 else 'form-table'
    out = f'\t<table class="{cls}">\n\t\t<colgroup>'
    out += '<col style="width:140px"><col><col style="width:140px"><col>' if col2 else '<col style="width:160px"><col>'
    out += '</colgroup>\n\t\t<tbody>\n'
    for r in rows:
        if col2 and len(r) == 4:
            out += f'\t\t<tr><th>{r[0]}</th><td>{r[1]}</td><th>{r[2]}</th><td>{r[3]}</td></tr>\n'
        elif col2:
            out += f'\t\t<tr><th>{r[0]}</th><td colspan="3">{r[1]}</td></tr>\n'
        else:
            out += f'\t\t<tr><th>{r[0]}</th><td>{r[1]}</td></tr>\n'
    out += '\t\t</tbody>\n\t</table>\n'
    return out


def stats(items, col5=False):
    cls = 'stat-grid col5' if col5 else 'stat-grid'
    out = f'\t<div class="{cls}">\n'
    for it in items:
        label, val = it[0], it[1]
        extra = it[2] if len(it) > 2 else ''
        main = ' main' if len(it) > 3 and it[3] else ''
        out += f'\t\t<div class="stat{main}"><span>{label}</span><strong>{val}<small>{extra}</small></strong></div>\n'
    out += '\t</div>\n'
    return out


def box(title, inner, small='', right='', nopad=True):
    pad = ' nopad' if nopad else ''
    sm = ''
    return f'\t<div class="box">\n\t\t<div class="box-head"><h3>{title}{sm}</h3><div class="inline">{right}</div></div>\n\t\t<div class="box-body{pad}">\n{inner}\t\t</div>\n\t</div>\n'


def search_bar(fields, grow_placeholder='검색어'):
    out = '\t\t<form class="search-bar" data-demo>\n'
    for f in fields:
        if isinstance(f, list):
            out += '\t\t\t<select class="sm">' + ''.join(f'<option>{o}</option>' for o in f) + '</select>\n'
        elif f == '|':
            out += '\t\t\t<span class="sep"></span>\n'
        else:
            out += f'\t\t\t{f}\n'
    out += f'\t\t\t<input type="text" class="grow" placeholder="{grow_placeholder}">\n'
    out += '\t\t\t<button type="submit" class="btn-navy small"><i class="ti ti-search"></i> 검색</button>\n\t\t</form>\n'
    return out


def list_info(total, extra=''):
    return f'\t\t<div class="list-info"><span>총 <b>{total}</b>건</span><span>{extra}</span></div>\n'


def paging():
    return '\t\t<div class="list-paging"><a href="#">&laquo;</a><strong>1</strong><a href="#">2</a><a href="#">3</a><a href="#">4</a><a href="#">5</a><a href="#">&raquo;</a></div>\n'


def list_btn(left='', right=''):
    return f'\t\t<div class="list-btn"><div class="left">{left}</div><div class="right">{right}</div></div>\n'


def badge(txt, color='gray'):
    return f'<span class="badge {color}">{txt}</span>'


HEALTH = {'g': ('양호', 'green'), 'y': ('주의', 'orange'), 'r': ('위험', 'red')}
def health(level, reasons=''):
    """고객 사이트 건강도 신호등 : PHP·SSL·백업·만료·마지막 수정 합산"""
    n, c = HEALTH[level]
    return f'<span class="health {c}" title="{reasons}"><i></i>{n}</span>'


def pick(txt, opts):
    """목록 단계 배지 : 클릭 시 레이어에서 값 선택. opts: [(이름, 색)]"""
    color = dict(opts).get(txt, 'gray')
    data = '|'.join(f'{n}:{c}' for n, c in opts)
    return f'<span class="badge {color} pick" data-pick="{data}" title="클릭하여 변경">{txt}</span>'


def btn(txt, cls='btn-white small', href='#', attrs=''):
    return f'<a href="{href}" class="{cls}" {attrs}>{txt}</a>'


def inp(name='', val='', cls='', ph='', typ='text'):
    extra = ''
    if typ == 'date':
        typ = 'text'; cls = (cls + ' date').strip(); ph = ph or 'YYYY-MM-DD'; extra = ' data-date autocomplete="off"'
    c = f' class="{cls}"' if cls else ''
    return f'<input type="{typ}" name="{name}" value="{val}"{c} placeholder="{ph}"{extra}>'


def biz_ocr(fid='bizocr'):
    """사업자등록증 업로드 → OCR 자동 입력 줄. 같은 폼(또는 data-biz-scope) 안의 input[name=biz_*] 을 채움"""
    return ('<div class="biz-ocr" data-biz-ocr>'
            f'<label for="{fid}" class="drop"><i class="ti ti-upload"></i><b>사업자등록증을 올리면 자동 입력</b><span>사진·PDF 드래그 또는 클릭 · 사업자명·번호·대표자·업태/종목·주소</span></label>'
            f'<input type="file" id="{fid}" accept="image/*,.pdf" hidden>'
            '<div class="ocr-status" hidden><i class="ti ti-check"></i><span></span></div>'
            '</div>')


def sel(opts, cls='sm', name=''):
    return f'<select name="{name}" class="{cls}">' + ''.join(f'<option>{o}</option>' for o in opts) + '</select>'


def steps(names, current):
    out = '<div class="step-flow">'
    for i, n in enumerate(names):
        c = 'done' if i < current else ('on' if i == current else '')
        out += f'<span class="{c}">{n}</span>'
        if i < len(names) - 1:
            out += '<i class="ti ti-chevron-right"></i>'
    return out + '</div>'


def tabs(items):
    """items: [(id, name, html)]"""
    ul = '<!--tabs-->\t<div class="box">\n\t<ul class="tab">\n'
    con = ''
    for i, (tid, name, html) in enumerate(items):
        on = ' class="on"' if i == 0 else ''
        ul += f'\t\t<li{on}><a href="#" data-tab="#{tid}">{name}</a></li>\n'
        con += f'<!--tab:{tid}:{name}-->\t<div class="tab-con{" on" if i == 0 else ""}" id="{tid}">\n{html}\t</div>\n<!--/tab-->'
    return ul + '\t</ul>\n' + con + '\t</div>\n<!--/tabs-->'


def popup(pid, title, inner, foot='', size=''):
    s = f' {size}' if size else ''
    f = foot or '<button type="button" class="btn-white" data-pop-close>닫기</button><button type="button" class="btn-main">저장</button>'
    return f'''<div class="pop" id="{pid}">
	<div class="pop-bg"></div>
	<div class="pop-box{s}">
		<div class="pop-head"><h3>{title}</h3><button type="button" class="pop-close">&times;</button></div>
		<div class="pop-body">
{inner}		</div>
		<div class="pop-foot">{f}</div>
	</div>
</div>
'''
