# -*- coding: utf-8 -*-
"""고객 마이페이지 (client/) — 웹앱형"""
from gen_common import OUT, FA, VER, badge, steps, os, icons

NAV = [('home', '홈', 'index.html', 'ti-home'), ('project', '내 프로젝트', 'project_list.html', 'ti-folder-open'), ('request', '요청사항', 'request_list.html', 'ti-tools'), ('service', '서비스·만료', 'service_list.html', 'ti-server'), ('payment', '결제·계산서', 'payment_list.html', 'ti-file-invoice')]


LMENU = {
    'home':    [('홈', 'index.html'), ('알림·공지', 'notice_list.html'), ('내 정보', 'profile.html'), ('이용안내', 'guide.html')],
    'project': [('내 프로젝트', 'project_list.html'), ('시안·파일', 'project_view.html'), ('일정', 'project_view.html')],
    'request': [('요청사항', 'request_list.html'), ('수정·AS 요청', 'request_form.html'), ('상담 문의', 'request_form.html')],
    'service': [('이용 중인 서비스', 'service_list.html'), ('만료·연장', 'service_list.html'), ('요금 안내', 'guide.html')],
    'payment': [('결제·계산서', 'payment_list.html'), ('입금 계좌', 'payment_list.html'), ('사업자 정보', 'profile.html')],
}
INSIGHT = [
    ('#', 'insight_1.svg', '트렌드', '학원 홈페이지, 이제 \'상담 신청\'보다 \'카톡 상담\'이 먼저', '2026년 학원 사이트 문의의 62%가 카카오 채널로 — 홈페이지에 채널 버튼만 달아도 문의가 늘어납니다', 'news'),
    ('#', 'insight_2.svg', '보안', '2027년 1월부터 SSL 없는 사이트는 크롬에서 더 크게 경고', '수강 신청 폼이 있는 사이트라면 필수 — 현재 이용 중인 인증서 만료일을 확인해 두세요', 'news'),
    ('service_list.html', 'insight_3.svg', '이지워크', '수강신청·결제까지 홈페이지에서 — 학원 전용 신청 모듈', '지금 쓰시는 그누보드 사이트에 그대로 붙습니다 · 월 33,000원부터', 'ew'),
    ('#', 'insight_4.svg', 'AI', '학원 블로그 글, AI로 주 1회 자동 발행하는 곳이 늘었다', '네이버 검색 노출용 콘텐츠를 사람이 다 쓰던 시대는 지났습니다 — 어디까지 맡길지가 관건', 'news'),
]
RPANEL = '''<aside id="cl-right">
	<div class="widget manager">
		<h3>담당자</h3>
		<div class="mg"><img src="../assets/img/user.svg" alt=""><div><b>김기태</b><small>디자인·개발 담당</small></div></div>
		<div class="mg-btn"><a href="tel:010-0000-0000"><i class="ti ti-phone"></i> 전화</a><a href="#"><i class="ti ti-message"></i> 카톡</a><a href="request_form.html"><i class="ti ti-edit"></i> 요청</a></div>
	</div>
	<div class="widget expire">
		<h3>만료 예정</h3>
		<ul><li><span>호스팅 1G</span><b>D-352</b></li><li><span>hanbit.co.kr</span><b>D-352</b></li><li><span>SSL</span><b>자동 갱신</b></li></ul>
		<a href="service_list.html" class="more">서비스·만료 보기</a>
	</div>
	<div class="widget news">
		<h3>교육 업계 IT 소식</h3>
'''
INSIGHT_HTML = None  # 아래에서 채움

def cpage(fn, title, active, body, h2=None, small='', extra_pop=''):
    gnb = ''.join(f'<li{" class=\"on\"" if k == active else ""}><a href="{h}">{n}</a></li>' for k, n, h, i in NAV)
    tab = ''.join(f'<li{" class=\"on\"" if k == active else ""}><a href="{h}"><i class="ti {i}"></i>{n}</a></li>' for k, n, h, i in NAV)
    nav_name = dict((k, n) for k, n, h, i in NAV)[active]
    lm = ''.join(f'<li{" class=\"on\"" if h == fn else ""}><a href="{h}">{n}</a></li>' for n, h in LMENU.get(active, []))
    lpanel = f'''<aside id="cl-left">
	<div class="lmenu"><h2>{nav_name}</h2><ul>{lm}</ul></div>
	<div class="lnotice"><h3>공지·안내 <a href="notice_list.html">전체</a></h3>
		<ul>
			<li><a href="notice_view.html"><span class="badge red">공지</span>연말 휴무 안내 (12/25, 1/1)<small>12-10</small></a></li>
			<li><a href="notice_view.html"><span class="badge gray">안내</span>호스팅 서버 정기 점검 (12/23 23:00~)<small>12-08</small></a></li>
			<li><a href="notice_view.html"><span class="badge gray">안내</span>세금계산서 발행 일정 안내<small>12-01</small></a></li>
		</ul>
	</div>
</aside>
'''
    rpanel = RPANEL + insight(INSIGHT, side=True) + '\t</div>\n</aside>\n'
    html = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>{title} - 이지워크 고객센터</title>
{FA}
<link rel="stylesheet" href="../assets/css/reset.css?v={VER}">
<link rel="stylesheet" href="../assets/css/client.css?v={VER}">
</head>
<body>
<header id="header">
	<div class="inner">
		<a href="index.html" class="logo">EasyWork<span>고객센터</span></a>
		<ul class="gnb">{gnb}</ul>
		<ul class="util">
			<li><a href="notice_list.html" title="알림"><i class="ti ti-bell"></i><span class="badge-cnt">2</span></a></li>
			<li><a href="profile.html" title="내 정보"><i class="ti ti-user"></i></a></li>
		</ul>
	</div>
</header>
<div id="container">
{lpanel}<main id="cl-main">
	<div class="page-head"><h2>{h2 or title}<small>{small}</small></h2></div>
{body}</main>
{rpanel}</div>
<footer id="footer">(주)이지워크 고객센터 · 02-000-0000 · 평일 09:00~18:00</footer>
<nav id="tabbar"><ul>{tab}</ul></nav>
{extra_pop}<script src="../assets/js/ui.js"></script>
</body>
</html>
'''
    with open(os.path.join(OUT, 'client', fn), 'w', encoding='utf-8') as f:
        f.write(icons(html))
    print('  client/' + fn)


def box(title, inner, right='', nopad=True):
    r = f'<a href="{right[1]}">{right[0]}</a>' if right else ''
    return f'\t<div class="box"><div class="box-head"><h3>{title}</h3>{r}</div><div class="box-body{" nopad" if nopad else ""}">\n{inner}\t</div></div>\n'


def card(href, top_left, tit, subs, right_b='', right_s='', extra=''):
    sub = ''.join(f'<span>{s}</span>' for s in subs)
    right = f'<div class="card-right"><b>{right_b}</b><small>{right_s}</small></div>' if right_b or right_s else ''
    return f'\t\t<li><a href="{href}"><div class="card-top"><div>{top_left}</div>{right}</div><div class="card-tit">{tit}</div><div class="card-sub">{sub}</div>{extra}</a></li>\n'


def cards(items):
    return '\t<ul class="card-list">\n' + ''.join(items) + '\t</ul>\n'


def insight(items, side=False):
    """IT 소식·상품 카드 : 이미지 배경 위 텍스트. kind='news'|'ew'(이지워크 상품)"""
    out = '\t<ul class="insight' + (' side' if side else '') + '">\n'
    for href, img, tag, tit, desc, kind in items:
        cls = ' class="ew"' if kind == 'ew' else ''
        out += f'\t\t<li{cls}><a href="{href}" style="background-image:url(../assets/img/{img})"><span class="tag">{tag}</span><b>{tit}</b><small>{desc}</small></a></li>\n'
    return out + '\t</ul>\n'


def info(rows):
    return '\t<ul class="info-list">\n' + ''.join(f'\t\t<li><span>{k}</span><div>{v}</div></li>\n' for k, v in rows) + '\t</ul>\n'


def form(rows):
    return '\t<ul class="form-list">\n' + ''.join(f'\t\t<li><label class="tit">{k}</label>{v}</li>\n' for k, v in rows) + '\t</ul>\n'


def inp(val='', ph='', typ='text', ro=False):
    return f'<input type="{typ}" value="{val}" placeholder="{ph}"{" readonly" if ro else ""}>'


def sel(opts):
    return '<select>' + ''.join(f'<option>{o}</option>' for o in opts) + '</select>'


def popup(pid, title, inner, foot=''):
    f = foot or '<button type="button" class="btn-white" data-pop-close>닫기</button><button type="button" class="btn-main">확인</button>'
    return f'<div class="pop" id="{pid}"><div class="pop-bg"></div><div class="pop-box"><div class="pop-head"><h3>{title}</h3><button type="button" class="pop-close">&times;</button></div><div class="pop-body">\n{inner}</div><div class="pop-foot">{f}</div></div></div>\n'


# 로그인
login = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>로그인 - 이지워크 고객센터</title>
{FA}
<link rel="stylesheet" href="../assets/css/reset.css?v={VER}">
<link rel="stylesheet" href="../assets/css/client.css?v={VER}">
</head>
<body>
<div id="login">
	<div class="login-banner" style="background-image:url(../assets/img/login_bg.svg)">
		<div class="txt"><span class="tag">EasyWork 고객센터</span><b>홈페이지 운영,<br>여기서 한 번에.</b><small>수정 요청 · 시안 확인 · 호스팅·도메인 만료 · 세금계산서까지<br>이메일 대신 마이페이지에서 처리하세요.</small></div>
		<ul class="banner-dots"><li class="on"></li><li></li><li></li></ul>
	</div>
	<div class="login-box">
		<h1>EasyWork<span>이지워크 고객센터</span></h1>
		<form class="login-form" data-demo>
			<input type="text" placeholder="고객 아이디" autocomplete="username">
			<input type="password" placeholder="비밀번호" autocomplete="current-password">
			<div class="opt"><label><input type="checkbox"> 로그인 유지</label><a href="#">비밀번호 찾기</a></div>
			<button type="submit" class="btn-navy large block">로그인</button>
		</form>
		<p class="copy">아이디는 계약 시 안내드린 고객 ID입니다.<br>문의 02-000-0000 · help@easywork.kr</p>
	</div>
</div>
<script src="../assets/js/ui.js"></script>
</body>
</html>
'''
open(os.path.join(OUT, 'client', 'login.html'), 'w', encoding='utf-8').write(icons(login))
print('  client/login.html')

# 홈
body = '''\t<div class="welcome"><b>한빛교육그룹 박지영님, 안녕하세요.</b><small>진행 중인 프로젝트 1건 · 만료 예정 서비스 0건 · 미납 0원</small>
\t\t<div class="quick">
\t\t\t<a href="request_form.html"><i class="ti ti-edit"></i>수정 요청</a>
\t\t\t<a href="project_view.html"><i class="ti ti-photo"></i>시안 확인</a>
\t\t\t<a href="service_list.html"><i class="ti ti-refresh"></i>기간 연장</a>
\t\t\t<a href="payment_list.html"><i class="ti ti-file-invoice"></i>계산서</a>
\t\t\t<a href="guide.html"><i class="ti ti-help-circle"></i>이용안내</a>
\t\t\t<a href="profile.html"><i class="ti ti-user"></i>내 정보</a>
\t\t</div>
\t</div>
'''
body += '\t<div class="stat-grid"><div class="stat"><span>진행 프로젝트</span><strong>1<small>건</small></strong></div><div class="stat"><span>처리중 요청</span><strong>1<small>건</small></strong></div><div class="stat"><span>이용 서비스</span><strong>3<small>건</small></strong></div><div class="stat"><span>잔여 포인트</span><strong>120<small>P</small></strong></div></div>\n'
body += '<div class="grid2">\n'
body += box('확인이 필요한 항목', cards([
    card('project_view.html', badge('시안 확인', 'blue'), '한빛교육그룹 홈페이지 2차 시안', ['디자인 단계', '12-12 등록'], '', '<span class="d-day">확인 요청</span>'),
    card('payment_list.html', badge('입금 안내', 'orange'), '잔금 3,520,000원 (오픈 시)', ['2027-01-15 예정'], '', ''),
]))
body += box('최근 요청', cards([
    card('request_view.html', badge('완료', 'green'), '수강신청 페이지 문구 수정', ['텍스트 수정', '12-10'], '', '김기태'),
    card('request_view.html', badge('완료', 'green'), '메인 팝업 교체', ['이미지 수정', '12-02'], '', '김기태'),
]), ('전체', 'request_list.html'))
body += '</div>\n'
body += box('공지·안내', cards([
    card('notice_view.html', badge('공지', 'red'), '연말 휴무 안내 (12/25, 1/1)', ['이지워크', '12-10']),
    card('notice_view.html', badge('안내', 'gray'), '호스팅 서버 정기 점검 (12/23 23:00~)', ['이지워크', '12-08']),
]), ('전체', 'notice_list.html'))
body += box('교육 업계 IT 소식', insight(INSIGHT), ('더 보기', 'notice_list.html'))
body = body.replace('\t<div class="box"><div class="box-head"><h3>공지·안내</h3>', '\t<div class="box m-only"><div class="box-head"><h3>공지·안내</h3>').replace('\t<div class="box"><div class="box-head"><h3>교육 업계 IT 소식</h3>', '\t<div class="box m-only"><div class="box-head"><h3>교육 업계 IT 소식</h3>')
cpage('index.html', '홈', 'home', body, h2='마이페이지', small='한빛교육그룹')

# 프로젝트 목록
body = '\t<ul class="tab"><li class="on"><a href="#" data-tab="#p-ing">진행중 (1)</a></li><li><a href="#" data-tab="#p-done">완료 (5)</a></li></ul>\n'
body += '<div class="tab-con on" id="p-ing">' + cards([card('project_view.html', badge('디자인', 'blue') + ' ' + badge('홈페이지', 'line'), '한빛교육그룹 홈페이지', ['계약 2026-11-20', '오픈 예정 2027-01-15'], '45%', '진행률', '<div class="progress"><i style="width:45%"></i></div>')]) + '</div>\n'
body += '<div class="tab-con" id="p-done">' + cards([
    card('project_view.html', badge('완료', 'green') + ' ' + badge('홈페이지', 'line'), '한빛어학원 홈페이지', ['오픈 2025-09-01', 'hanbit-lang.co.kr']),
    card('project_view.html', badge('완료', 'green') + ' ' + badge('솔루션', 'line'), '온라인 강의 신청 시스템', ['오픈 2024-06-15']),
    card('project_view.html', badge('완료', 'green') + ' ' + badge('홈페이지', 'line'), '한빛교육 구 홈페이지', ['오픈 2021-03-10', '종료']),
]) + '</div>\n'
cpage('project_list.html', '내 프로젝트', 'project', '<div class="box">' + body + '</div>')

# 프로젝트 상세
body = '''\t<div class="box"><div class="box-body">
\t\t<div class="card-top"><div>''' + badge('디자인', 'blue') + badge('홈페이지', 'line') + '''</div><small class="fc-gray fs-xs">P2026-0031</small></div>
\t\t<div class="card-tit" style="font-size:18px;margin-bottom:10px">한빛교육그룹 홈페이지</div>
\t\t''' + steps(['계약', '기획', '디자인', '퍼블리싱', '개발', '검수', '오픈'], 2) + '''
\t</div></div>
'''
body += '\t<div class="box"><ul class="tab"><li class="on"><a href="#" data-tab="#pv-1">진행 현황</a></li><li><a href="#" data-tab="#pv-2">시안·파일</a></li><li><a href="#" data-tab="#pv-3">계약·결제</a></li><li><a href="#" data-tab="#pv-4">소통</a></li></ul>\n'
body += '<div class="tab-con on" id="pv-1">' + info([('담당자', '기획 유양희 · 디자인 김기태 · 개발 묵'), ('계약일', '2026-11-20'), ('오픈 예정', '2027-01-15 (D-33)'), ('현재 단계', '디자인 — 2차 시안 확인 요청 중'), ('다음 일정', '디자인 완료 12-20 → 퍼블리싱')]) + '<ul class="timeline" style="padding:16px"><li><span class="date">12-12</span><span class="dot"><i></i></span><span class="txt"><b>2차 시안 등록</b><small>메인 비주얼 2안 — 확인 요청</small></span></li><li><span class="date">12-08</span><span class="dot"><i></i></span><span class="txt"><b>1차 시안 피드백 반영</b><small>색상 진하게</small></span></li><li><span class="date">11-28</span><span class="dot"><i></i></span><span class="txt"><b>기획 완료</b><small>사이트맵·메뉴 확정</small></span></li><li><span class="date">11-20</span><span class="dot"><i></i></span><span class="txt"><b>계약</b><small>계약금 입금 확인</small></span></li></ul></div>\n'
body += '<div class="tab-con" id="pv-2">' + cards([
    card('#', badge('시안', 'blue') + ' ' + badge('확인 요청', 'red'), '2차 시안 — 메인 비주얼 A/B안', ['12-12', 'main_v2.jpg · 2.1MB'], '', ''),
    card('#', badge('시안', 'blue'), '1차 시안', ['12-05', 'main_v1.jpg'], '', '확인 완료'),
    card('#', badge('문서', 'gray'), '기획안 v3 (사이트맵)', ['11-28', 'hwp · 3.4MB'], '', ''),
]) + '<div class="form-btn col2" style="padding:12px 16px"><button type="button" class="btn-main" data-pop="#pop-confirm">2차 시안 승인</button><a href="request_form.html" class="btn-white">수정 의견 보내기</a></div></div>\n'
body += '<div class="tab-con" id="pv-3">' + info([('계약금액', '8,800,000원 (VAT 별도)'), ('계약금', '2,640,000 ' + badge('입금 완료', 'green')), ('중도금', '2,640,000 ' + badge('입금 완료', 'green')), ('잔금', '3,520,000 ' + badge('오픈 시', 'gray')), ('세금계산서', '2건 발행 · <a href="payment_list.html" class="fc-main">보기</a>'), ('입금 계좌', '국민은행 000-000-000000 (주)이지워크')]) + '</div>\n'
body += '<div class="tab-con" id="pv-4"><ul class="comment-list"><li><div class="who"><b>김기태 (이지워크)</b>12-12 17:20</div>2차 시안 업로드했습니다. 메인 비주얼 2안 중 선택 부탁드립니다.</li><li class="me"><div class="who"><b>박지영 (나)</b>12-08 15:40</div>1차 시안 확인했습니다. 색상은 조금 더 진하게 가주세요.</li></ul><form class="comment-write" data-demo><textarea placeholder="메시지"></textarea><button type="submit" class="btn-navy">전송</button></form></div>\n'
body += '</div>\n'
cpage('project_view.html', '프로젝트 상세', 'project', body, extra_pop=popup('pop-confirm', '시안 승인', '<p class="fs-sm">2차 시안을 승인하면 퍼블리싱 단계로 진행됩니다. 승인 후 디자인 수정은 추가 비용이 발생할 수 있습니다.</p><ul class="form-list mt10"><li><label class="tit">선택</label>' + sel(['A안 (블루 톤)', 'B안 (네이비 톤)']) + '</li><li><label class="tit">메모</label><textarea style="height:80px"></textarea></li></ul>', '<button type="button" class="btn-white" data-pop-close>취소</button><button type="button" class="btn-main">승인</button>'))

# 요청사항
body = '\t<div class="box"><ul class="tab"><li class="on"><a href="#" data-tab="#r-ing">처리중 (1)</a></li><li><a href="#" data-tab="#r-done">완료 (11)</a></li></ul>\n'
body += '<div class="tab-con on" id="r-ing">' + cards([card('request_view.html', badge('고객 확인', 'orange') + ' ' + badge('텍스트', 'line'), '푸터 사업자 정보 변경', ['R2026-0405', '12-11 접수', '담당 김기태'], '', '확인 요청')]) + '</div>\n'
body += '<div class="tab-con" id="r-done">' + cards([
    card('request_view.html', badge('완료', 'green') + ' ' + badge('텍스트', 'line'), '수강신청 페이지 문구 수정', ['12-10', '무상'], '', ''),
    card('request_view.html', badge('완료', 'green') + ' ' + badge('이미지', 'line'), '메인 팝업 교체', ['12-02', '무상'], '', ''),
    card('request_view.html', badge('완료', 'green') + ' ' + badge('기능', 'line'), '수강 신청 폼 항목 추가', ['11-15', '유료 110,000'], '', ''),
]) + '</div></div>\n'
body += '<div class="form-btn"><a href="request_form.html" class="btn-main large block">수정·AS 요청하기</a></div>\n'
cpage('request_list.html', '요청사항', 'request', body, small='이메일 대신 여기서 요청하면 처리 현황이 기록됩니다')

body = '<form data-demo>\n' + '<div class="box">' + form([
    ('대상 사이트', sel(['한빛교육그룹 홈페이지 (hanbit.co.kr)', '한빛어학원 홈페이지'])),
    ('요청 유형', sel(['텍스트 수정', '이미지 수정', '기능 수정·추가', '장애 신고', '기타'])),
    ('제목<span class="req">*</span>', inp('', '예) 메인 인사말 문구 변경')),
    ('내용<span class="req">*</span>', '<textarea placeholder="수정할 페이지 주소와 변경 내용을 적어주세요. 이미지는 아래에 첨부해 주세요."></textarea>'),
    ('첨부파일', '<div class="filebox"><input type="text" class="upload-name" readonly placeholder="이미지, 원고 파일"><label class="btn-white" for="cf1">선택</label><input type="file" id="cf1" multiple></div>'),
    ('희망 처리일', inp(typ='date')),
    ('알림 받기', '<div class="chk-group"><label><input type="checkbox" checked> 알림톡</label><label><input type="checkbox" checked> 이메일</label></div>'),
]) + '</div>\n<p class="notice-box info">유지보수 계약 고객은 텍스트·이미지 수정이 월 5건까지 무상입니다. 기능 추가는 견적 후 진행됩니다. (잔여 포인트 120P)</p>\n<div class="form-btn col2"><a href="request_list.html" class="btn-white">취소</a><button type="submit" class="btn-main">요청 등록</button></div>\n</form>\n'
cpage('request_form.html', '수정·AS 요청', 'request', body)

body = '<div class="box"><div class="box-body"><div class="card-top"><div>' + badge('고객 확인', 'orange') + badge('텍스트', 'line') + '</div><small class="fc-gray fs-xs">R2026-0405</small></div><div class="card-tit" style="font-size:17px;margin-bottom:10px">푸터 사업자 정보 변경</div>' + steps(['접수', '담당 배정', '작업중', '고객 확인', '완료'], 3) + '</div>'
body += info([('대상', '한빛교육그룹 홈페이지'), ('접수', '2026-12-11 10:20'), ('담당', '김기태'), ('처리 구분', '무상 (유지보수)')]) + '<div class="view-content">푸터의 사업자번호가 구 번호로 되어 있습니다. 123-45-67890으로 변경 부탁드립니다. 대표자명도 "박대표"로 수정해 주세요.</div><div class="view-file"><b>첨부</b> <a href="#">사업자등록증.pdf</a></div></div>\n'
body += '<div class="box"><div class="box-head"><h3>처리 내용</h3></div><ul class="comment-list"><li><div class="who"><b>김기태 (이지워크)</b>12-11 14:05</div>푸터 사업자번호·대표자명 변경 완료했습니다. 확인 후 완료 처리 부탁드립니다. (캐시 때문에 새로고침이 필요할 수 있습니다)</li><li class="me"><div class="who"><b>박지영 (나)</b>12-11 10:20</div>요청 등록</li></ul><form class="comment-write" data-demo><textarea placeholder="추가 의견"></textarea><button type="submit" class="btn-navy">전송</button></form></div>\n'
body += '<div class="form-btn col2"><button type="button" class="btn-white">추가 수정 요청</button><button type="button" class="btn-green">확인 · 완료 처리</button></div>\n'
cpage('request_view.html', '요청 상세', 'request', body)

# 서비스·만료
body = '<div class="box"><div class="box-head"><h3>이용 중인 서비스</h3><a href="guide.html">이용안내</a></div>' + cards([
    card('#', badge('호스팅', 'navy'), '웹호스팅 1G (한빛교육그룹 홈페이지)', ['2026-12-01 ~ 2027-11-30', '165,000원/년'], 'D-352', '잔여'),
    card('#', badge('도메인', 'blue'), 'hanbit.co.kr', ['2026-12-01 ~ 2027-11-30', '22,000원/년'], 'D-352', '잔여'),
    card('#', badge('도메인', 'blue'), 'hanbit.com', ['2026-12-01 ~ 2027-11-30', '16,500원/년'], 'D-352', '잔여'),
    card('#', badge('SSL', 'gray'), 'Let\'s Encrypt (자동 갱신)', ['hanbit.co.kr', '무료'], '-', ''),
    card('#', badge('호스팅', 'navy') + ' ' + badge('만료', 'red'), '웹호스팅 1G (한빛어학원 홈페이지)', ['2025-09-01 ~ 2026-08-31', '165,000원/년'], '<span class="d-day">만료</span>', ''),
]) + '</div>\n'
body += '<div class="box"><div class="box-head"><h3>유지보수</h3></div>' + info([('계약', badge('미계약', 'gray')), ('안내', '월 정액 100,000원 — 텍스트·이미지 수정 월 5건 무상, 장애 우선 처리')]) + '<div style="padding:0 16px 16px"><button type="button" class="btn-navy block" data-pop="#pop-maint">유지보수 계약 문의</button></div></div>\n'
body += '<div class="form-btn col2"><button type="button" class="btn-main" data-pop="#pop-extend">기간 연장 신청</button><a href="payment_list.html" class="btn-white">결제 내역</a></div>\n'
pops = popup('pop-extend', '기간 연장 신청', '<ul class="form-list"><li><label class="tit">연장 대상</label><div class="chk-group" style="flex-direction:column;align-items:flex-start"><label><input type="checkbox" checked> 웹호스팅 1G · 165,000원</label><label><input type="checkbox" checked> hanbit.co.kr · 22,000원</label><label><input type="checkbox"> hanbit.com · 16,500원</label></div></li><li><label class="tit">연장 기간</label>' + sel(['1년', '2년', '3년']) + '</li><li><label class="tit">결제 방법</label>' + sel(['계좌이체 (세금계산서 발행)', '카드 결제']) + '</li><li><label class="tit">합계</label><b class="fc-main" style="font-size:18px">205,700원</b> <small class="fc-gray">(VAT 포함)</small></li></ul>', '<button type="button" class="btn-white" data-pop-close>취소</button><button type="button" class="btn-main">신청</button>')
pops += popup('pop-maint', '유지보수 계약 문의', '<ul class="form-list"><li><label class="tit">대상 사이트</label>' + sel(['한빛교육그룹 홈페이지']) + '</li><li><label class="tit">희망 구분</label>' + sel(['월 정액', '연 정액', '건별']) + '</li><li><label class="tit">문의 내용</label><textarea style="height:90px"></textarea></li></ul>', '<button type="button" class="btn-white" data-pop-close>취소</button><button type="button" class="btn-main">문의</button>')
cpage('service_list.html', '서비스·만료', 'service', body, extra_pop=pops)

# 결제·계산서
body = '<div class="stat-grid"><div class="stat"><span>미납</span><strong>0<small>원</small></strong></div><div class="stat"><span>다음 결제 예정</span><strong>3,520,000<small>원</small></strong></div></div>\n'
body += '<div class="box"><ul class="tab"><li class="on"><a href="#" data-tab="#pay-1">결제·입금</a></li><li><a href="#" data-tab="#pay-2">세금계산서</a></li><li><a href="#" data-tab="#pay-3">정기결제</a></li></ul>\n'
body += '<div class="tab-con on" id="pay-1">' + cards([
    card('#', badge('입금 완료', 'green'), '홈페이지 제작 중도금', ['2026-12-05', '계좌이체'], '2,904,000', 'VAT 포함'),
    card('#', badge('입금 완료', 'green'), '호스팅·도메인 1년', ['2026-12-01', '계좌이체'], '223,850', 'VAT 포함'),
    card('#', badge('입금 완료', 'green'), '홈페이지 제작 계약금', ['2026-11-20', '계좌이체'], '2,904,000', 'VAT 포함'),
    card('#', badge('예정', 'gray'), '홈페이지 제작 잔금', ['오픈 시 (2027-01 예정)'], '3,872,000', 'VAT 포함'),
]) + '<div style="padding:0 16px 16px"><button type="button" class="btn-navy block" data-pop="#pop-bill">청구서 요청</button><p class="fs-xs fc-gray" style="margin-top:6px">세금계산서·청구서가 필요하면 요청하세요. 등록되면 알림톡으로 청구서 링크(카드결제·입금 안내)가 갑니다.</p></div></div>\n'
body += '<div class="tab-con" id="pay-2">' + cards([
    card('#', badge('발행', 'green') + ' ' + badge('한빛교육(주)', 'line'), '홈페이지 제작 중도금', ['2026-12-05', 'T2026-0401'], '2,904,000', '<span class="fc-main">PDF</span>'),
    card('#', badge('발행', 'green') + ' ' + badge('한빛교육(주)', 'line'), '호스팅·도메인 1년', ['2026-12-01', 'T2026-0398'], '223,850', '<span class="fc-main">PDF</span>'),
    card('#', badge('발행', 'green') + ' ' + badge('한빛교육(주)', 'line'), '홈페이지 제작 계약금', ['2026-11-20', 'T2026-0380'], '2,904,000', '<span class="fc-main">PDF</span>'),
]) + '<p class="notice-box" style="margin:12px 16px">계산서 수신 이메일: tax@hanbit.co.kr · 변경은 <a href="profile.html" class="fc-main">내 정보</a>에서</p></div>\n'
body += '<div class="tab-con" id="pay-3"><div class="empty">등록된 정기결제가 없습니다.<br><br><button type="button" class="btn-white small">카드 정기결제 등록</button></div></div>\n'
body += '</div>\n'
bill_pop = popup('pop-bill', '청구서 요청', '<form data-demo><div class="form-list"><label>청구 항목 <small class="fc-gray">여러 개 선택 가능</small></label><div class="chk-group"><label><input type="checkbox" checked> 홈페이지 제작 잔금 3,872,000</label><label><input type="checkbox" checked> 호스팅·도메인 연장 (2027-11-30 만료)</label><label><input type="checkbox"> SSL 갱신</label><label><input type="checkbox"> 기타 (아래에 적어주세요)</label></div><label>결제 방법</label><div class="chk-group"><label><input type="radio" name="pm" checked> 무통장 입금</label><label><input type="radio" name="pm"> 카드 결제</label></div><label>세금계산서</label><div class="chk-group"><label><input type="radio" name="tx" checked> 발행 요청 (tax@hanbit.co.kr)</label><label><input type="radio" name="tx"> 필요 없음</label></div><label>요청 내용</label><textarea style="height:70px" placeholder="예: 12월 20일까지 입금 예정입니다 / 계산서는 11월 말 일자로"></textarea></div></form>', foot='<button type="button" class="btn-white" data-pop-close>닫기</button><button type="button" class="btn-main">요청 보내기</button>')
cpage('payment_list.html', '결제·계산서', 'payment', body, extra_pop=bill_pop)

# 알림·공지
body = '<div class="box"><ul class="tab"><li class="on"><a href="#" data-tab="#n-1">알림 (2)</a></li><li><a href="#" data-tab="#n-2">공지·안내</a></li></ul>\n'
body += '<div class="tab-con on" id="n-1">' + cards([
    card('project_view.html', badge('시안', 'blue'), '2차 시안이 등록되었습니다. 확인 부탁드립니다.', ['한빛교육그룹 홈페이지', '12-12 17:20']),
    card('request_view.html', badge('요청', 'orange'), '"푸터 사업자 정보 변경" 처리 완료 — 확인 요청', ['R2026-0405', '12-11 14:05']),
    card('payment_list.html', badge('입금', 'green'), '중도금 2,904,000원 입금이 확인되었습니다.', ['12-05 11:00']),
    card('payment_list.html', badge('계산서', 'gray'), '세금계산서가 발행되었습니다. (T2026-0401)', ['12-05 11:02']),
]) + '</div>\n'
body += '<div class="tab-con" id="n-2">' + cards([
    card('notice_view.html', badge('공지', 'red'), '연말 휴무 안내 (12/25, 1/1)', ['이지워크', '12-10']),
    card('notice_view.html', badge('안내', 'gray'), '호스팅 서버 정기 점검 (12/23 23:00~01:00)', ['이지워크', '12-08']),
    card('notice_view.html', badge('안내', 'gray'), '고객센터(마이페이지) 오픈 안내', ['이지워크', '11-25']),
]) + '</div></div>\n'
cpage('notice_list.html', '알림·공지', 'home', body)
cpage('notice_view.html', '공지', 'home', '<div class="box"><div class="box-body"><div class="card-top"><div>' + badge('공지', 'red') + '</div><small class="fc-gray fs-xs">2026-12-10</small></div><div class="card-tit" style="font-size:17px">연말 휴무 안내 (12/25, 1/1)</div></div><div class="view-content">12월 25일(목)과 1월 1일(목)은 휴무입니다.<br>휴무일 장애 신고는 마이페이지 요청사항에 등록해 주시면 다음 영업일에 우선 처리됩니다.<br><br>감사합니다.<br>(주)이지워크</div></div><div class="form-btn"><a href="notice_list.html" class="btn-white">목록</a></div>')

# 내 정보
body = '<form data-demo>\n<div class="box"><div class="box-head"><h3>고객 계정</h3></div>' + form([('아이디', inp('hanbit01', ro=True)), ('고객명', inp('한빛교육그룹', ro=True)), ('비밀번호 변경', inp('', '새 비밀번호', 'password')), ('비밀번호 확인', inp('', '', 'password'))]) + '</div>\n'
body += '<div class="box"><div class="box-head"><h3>담당자</h3></div>' + form([('이름', inp('박지영')), ('휴대전화', inp('010-1234-5678', typ='tel')), ('이메일', inp('pjy@hanbit.co.kr', typ='email')), ('알림 수신', '<div class="chk-group"><label><input type="checkbox" checked> 알림톡</label><label><input type="checkbox" checked> 이메일</label><label><input type="checkbox"> 마케팅 정보</label></div>')]) + '</div>\n'
body += '<div class="box"><div class="box-head"><h3>사업자 · 세금계산서</h3><a href="#" data-pop="#pop-biz">사업자 추가</a></div>' + info([('기본 사업자', '한빛교육(주) · 123-45-67890'), ('대표자', '박대표'), ('계산서 이메일', inp('tax@hanbit.co.kr', typ='email')), ('추가 사업자', '한빛어학원 · 234-56-78901')]) + '</div>\n'
body += '<div class="form-btn col2"><a href="login.html" class="btn-white">로그아웃</a><button type="submit" class="btn-main">저장</button></div>\n</form>\n'
cpage('profile.html', '내 정보', 'home', body, extra_pop=popup('pop-biz', '사업자 추가', '<div data-biz-scope><div class="biz-ocr" data-biz-ocr><label for="cf2" class="drop"><i class="ti ti-upload"></i><b>사업자등록증을 올리면 자동 입력</b><span>사진·PDF</span></label><input type="file" id="cf2" accept="image/*,.pdf" hidden><div class="ocr-status" hidden><i class="ti ti-check"></i><span></span></div></div><ul class="form-list"><li><label class="tit">사업자명</label><input type="text" name="biz_name"></li><li><label class="tit">사업자번호</label><input type="text" name="biz_no" placeholder="000-00-00000"></li><li><label class="tit">대표자</label><input type="text" name="biz_ceo"></li><li><label class="tit">업태 / 종목</label><input type="text" name="biz_type"></li><li><label class="tit">주소</label><input type="text" name="biz_addr1"></li><li><label class="tit">계산서 이메일</label>' + inp('', 'tax@') + '</li></ul></div><ul class="form-list" hidden></ul>', '<button type="button" class="btn-white" data-pop-close>취소</button><button type="button" class="btn-main">등록</button>'))

# 이용안내
body = '<div class="box"><ul class="tab"><li class="on"><a href="#" data-tab="#g-1">관리자 접속</a></li><li><a href="#" data-tab="#g-2">FTP·메일</a></li><li><a href="#" data-tab="#g-3">자주 묻는 질문</a></li></ul>\n'
body += '<div class="tab-con on" id="g-1">' + info([('관리자 주소', '<a href="#" class="fc-main">https://hanbit.co.kr/admin</a>'), ('관리자 아이디', 'admin'), ('비밀번호', '•••••••• <button type="button" class="btn-white mini">재발급 요청</button>'), ('매뉴얼', '<a href="#" class="fc-main">홈페이지 관리자 사용법 (PDF)</a>')]) + '</div>\n'
body += '<div class="tab-con" id="g-2">' + info([('FTP 호스트', 'ftp.hanbit.co.kr : 21'), ('FTP 아이디', 'hanbit'), ('비밀번호', '•••••••• <button type="button" class="btn-white mini">재발급 요청</button>'), ('메일 계정', 'webmail.hanbit.co.kr'), ('안내', '보안을 위해 비밀번호는 표시되지 않습니다. 재발급 요청 시 담당자 휴대전화로 발송됩니다.')]) + '</div>\n'
body += '<div class="tab-con" id="g-3">' + cards([card('#', '', '사이트 수정은 어떻게 요청하나요?', ['요청사항 메뉴에서 등록하시면 담당자가 배정되고 처리 현황이 기록됩니다.']), card('#', '', '호스팅·도메인 기간 연장은?', ['서비스·만료 메뉴에서 연장 신청 → 입금 확인 후 자동 연장됩니다.']), card('#', '', '세금계산서 이메일을 바꾸고 싶어요', ['내 정보 > 사업자·세금계산서에서 변경합니다.'])]) + '</div></div>\n'
cpage('guide.html', '이용안내', 'home', body)
