# -*- coding: utf-8 -*-
"""관리자 5부 : 회원관리(홈페이지 회원, 코어) / 사이트설정(홈페이지)"""
from gen_common import *
def ai_btn(txt='AI 초안'):
    return btn('<i class="ti ti-wand"></i> ' + txt, 'btn-navy mini')

# ---------------- 회원관리 (목록·등록·상세는 customer_*.html) ----------------
body = box('회원 등급', table(['순서', '코드', '등급명', '권한 레벨', '자동 승급 조건', '회원 수', '사용', ''], [[str(i), inp('', c, 'sm'), inp('', n, 'md'), inp('', lv, 'sm'), inp('', cond, 'md'), cnt, '<input type="checkbox" checked>', btn('삭제', 'btn-red-line mini')] for i, (c, n, lv, cond, cnt) in enumerate([('normal', '일반', '2', '가입 시', '1,120'), ('regular', '정회원', '3', '관리자 승인', '98'), ('vip', '우수회원', '4', '글 50개 이상', '15'), ('blocked', '차단', '0', '-', '7')], 1)]) + list_btn(btn('+ 등급 추가', 'btn-white small'), '<span class="fs-xs fc-gray">권한 레벨은 게시판 읽기·쓰기 권한에 쓰입니다 (사이트설정 > 게시판 관리)</span>'))
page('member_level.html', '회원 등급', 'member', body)
page('member_leave.html', '탈퇴·휴면', 'member', '<form data-demo>\n' + box('휴면·탈퇴 정책', form_table([('휴면 전환', '<div class="inline">' + inp('', '365', 'sm') + '<span>일 미접속 시 휴면 (개인정보 분리 보관)</span></div>'), ('휴면 안내', '<div class="chk-group"><label><input type="checkbox" checked> 전환 30일 전 이메일</label></div>'), ('탈퇴 회원 보관', '<div class="inline">' + inp('', '30', 'sm') + '<span>일 후 파기 (설정 > 보안·파일과 동일)</span></div>'), ('탈퇴 시 게시글', '<div class="chk-group"><label><input type="radio" name="dl" checked> 유지 (작성자 "탈퇴회원")</label><label><input type="radio" name="dl"> 삭제</label></div>')])) + box('탈퇴·휴면 이력', table(['일자', '아이디', '구분', '사유', '파기 예정'], [['12-10', 'byebye', badge('탈퇴', 'red'), ('본인 요청', 'class="l"'), '2027-01-09'], ['12-01', 'oldman', badge('휴면', 'gray'), ('1년 미접속', 'class="l"'), '-']])) + '<div class="form-btn"><button type="submit" class="btn-main">저장</button></div>\n</form>\n')

# ---------------- 사이트설정 ----------------

# ---------------- 사이트 기본정보 (탭) ----------------
t_basic = form_table([
    ('사이트명', inp('', '(주)이지워크', 'md'), '도메인', inp('', 'https://easywork.kr', 'md')),
    ('회사명 (법인명)', inp('', '주식회사 이지워크', 'md'), '영문명', inp('', 'EasyWork Co., Ltd.', 'md')),
    ('대표자', inp('', '유양희', 'sm'), '사업자번호', '<span class="readonly">123-45-67890 (사업자 관리에서)</span>'),
    ('통신판매업', inp('', '제2020-서울금천-0000호', 'md'), '개인정보책임자', '<div class="inline">' + inp('', '김기태', 'sm') + inp('', 'privacy@easywork.kr', 'md') + '</div>'),
    ('푸터 문구', '<textarea style="height:60px">Copyright © EasyWork Co., Ltd. All rights reserved.</textarea>'),
    ('본사 주소', '<span class="readonly">지점·연락처 탭에서 "본사"로 지정된 곳이 기본 노출</span>'),
], col2=True)
t_branch = table(['순서', '지점명', '주소', '전화', '팩스', '이메일', '홈페이지', '지도 iframe 주소', '본사', '노출', ''], [
    [inp('', str(i), 'xs'), inp('', n, 'sm'), '<div class="inline">' + inp('', ad, 'lg') + btn('검색', 'btn-white mini') + '</div>', inp('', t, 'sm'), inp('', f, 'sm'), inp('', e, 'md'), inp('', h, 'md'), '<div class="inline">' + inp('', m, 'md', 'https://map.naver.com/... 또는 <iframe> 코드') + btn('미리보기', 'btn-white mini', attrs='data-pop="#pop-map"') + '</div>', '<input type="radio" name="hq"' + (' checked' if i == 1 else '') + '>', '<input type="checkbox" checked>', btn('삭제', 'btn-red-line mini')]
    for i, (n, ad, t, f, e, h, m) in enumerate([('본사 (서울)', '서울시 금천구 가산디지털1로 168 우림라이온스밸리 A-1311', '1544-6826', '02-6941-3990', 'help@easywork.kr', 'https://easywork.kr', 'https://map.naver.com/p/entry/place/00000000'), ('서울공장', '서울시 OO구 OO로 00', '02-000-0000', '', 'factory@easywork.kr', '', ''), ('청주공장', '충북 청주시 OO구 OO로 00', '043-000-0000', '', '', '', '')], 1)
]) + list_btn(btn('+ 지점 추가', 'btn-white small'), '<span class="fs-xs fc-gray">오시는길·푸터·문의 폼의 지점 선택에 그대로 사용 · 지도는 네이버·카카오·구글 지도 "퍼가기(공유)" 주소나 &lt;iframe&gt; 코드를 그대로 붙여넣기 — 비우면 주소로 카카오맵 자동 표시</span>')
t_hours = form_table([
    ('운영시간', table(['요일', '운영', '시작', '종료', '점심'], [[d, '<input type="checkbox"' + (' checked' if d in '월화수목금' else '') + '>', inp('', '09:00', 'xs'), inp('', '18:00', 'xs'), inp('', '12:00~13:00', 'sm')] for d in '월화수목금토일'])),
    ('휴무일', '<div class="chk-group"><label><input type="checkbox" checked> 토</label><label><input type="checkbox" checked> 일</label><label><input type="checkbox" checked> 법정 공휴일 (공공데이터 API 자동)</label></div>' + inp('', '2026-12-31 연말휴무, 2027-05-29 창립기념일', 'lg', '추가 휴무 — 날짜 메모, 쉼표 구분')),
    ('고객센터 안내', '<textarea style="height:60px">평일 09:00~18:00 (점심 12:00~13:00) · 주말·공휴일 휴무 · 긴급 장애는 010-0000-0000</textarea>'),
    ('운영 상태 표시', '<div class="chk-group"><label><input type="checkbox" checked> 홈페이지 상단에 "지금 운영중 / 휴무중" 자동 표시</label><label><input type="checkbox" checked> 휴무 시 문의 폼에 "다음 영업일 답변" 안내</label></div>'),
])
def legal(title, ver, body_txt):
    return form_table([('버전', '<div class="inline">' + inp('', ver, 'sm') + '<span>시행일</span>' + inp(typ='date', cls='sm', val='2026-01-01') + '</div>'), ('내용', '<textarea style="height:260px">' + body_txt + '</textarea>'), ('이력', '<span class="fs-xs fc-gray">v1.2 2025-06-01 · v1.1 2024-01-01 · v1.0 2020-01-01</span> ' + btn('이전 버전 보기', 'btn-white mini')), ('노출', '<div class="chk-group"><label><input type="checkbox" checked> 푸터 링크</label><label><input type="checkbox" checked> 회원가입·문의 폼 동의 항목</label></div>')])
t_lang = form_table([
    ('사용 언어', '<div class="chk-group"><label><input type="checkbox" checked disabled> 국문 (기본)</label><label><input type="checkbox" checked> 영문</label><label><input type="checkbox"> 중문(간체)</label><label><input type="checkbox"> 일문</label></div><span class="help">홍보용 홈페이지만 다국어 · ERP 관리자는 국문 고정</span>'),
    ('URL 방식', '<div class="chk-group"><label><input type="radio" name="lu" checked> /en/ 경로</label><label><input type="radio" name="lu"> en.도메인 서브도메인</label></div>', '기본 언어 감지', '<div class="chk-group"><label><input type="checkbox" checked> 브라우저 언어로 첫 진입 안내</label></div>'),
    ('번역 범위', '<div class="chk-group"><label><input type="checkbox" checked> 메뉴명</label><label><input type="checkbox" checked> 페이지 콘텐츠 (언어별 파일)</label><label><input type="checkbox" checked> 게시판 (언어별 게시판 또는 글 단위 언어 필드)</label><label><input type="checkbox"> 폼 라벨</label></div><span class="help">메뉴 관리에서 메뉴마다 언어별 이름·콘텐츠 입력 · 없는 언어는 국문으로 대체 표시</span>'),
    ('AI 번역', '<div class="chk-group"><label><input type="checkbox" checked> 페이지 저장 시 영문 초안 자동 생성 (시스템설정 > AI API)</label></div>'),
], col2=True)
t_seo = form_table([
    ('타이틀 규칙', inp('', '{페이지명} | {사이트명}', 'md') + '<span class="help">메인은 {사이트명} - {슬로건}</span>', '기본 설명', inp('', '프리미엄 홈페이지, 쇼핑몰, 모바일웹, ERP를 제작하는 (주)이지워크', 'lg')),
    ('기본 키워드', inp('', '홈페이지제작, 쇼핑몰제작, 유지보수, 웹호스팅', 'lg'), 'OG 이미지', '<div class="filebox"><input type="text" class="upload-name" readonly value="og.jpg"><label class="btn-white" for="og1">파일</label><input type="file" id="og1"></div>'),
    ('검색엔진 인증', '<div class="inline">' + inp('', '', 'md', '네이버 서치어드바이저') + inp('', '', 'md', '구글 서치콘솔') + '</div>'),
    ('분석 코드', '<div class="inline">' + inp('', '', 'md', 'GA4 측정 ID (G-…)') + inp('', '', 'md', '네이버 애널리틱스') + '</div>', '로봇', '<div class="chk-group"><label><input type="checkbox" checked> 색인 허용</label><label><input type="checkbox" checked> sitemap.xml 자동 생성</label><label><input type="checkbox" checked> robots.txt 자동</label></div>'),
    ('페이지별 SEO', '<span class="readonly">메뉴 관리의 각 메뉴에서 타이틀·설명·OG 개별 입력 (비우면 위 규칙)</span>'),
    ('추가 head 코드', '<textarea style="height:70px" placeholder="&lt;meta&gt; 등 추가 태그"></textarea>'),
], col2=True)
SITE_PAGES = [('site_default.html', '기본정보', t_basic), ('site_branch.html', '지점·연락처', t_branch), ('site_hours.html', '운영시간·휴무일', t_hours), ('site_terms.html', '이용약관', legal('이용약관', 'v1.2', '제1조 (목적) 이 약관은 …')), ('site_privacy.html', '개인정보처리방침', legal('개인정보처리방침', 'v1.3', '(주)이지워크는 개인정보보호법에 따라 …')), ('site_email.html', '이메일수집거부', legal('이메일무단수집거부', 'v1.0', '본 웹사이트에 게시된 이메일 주소가 전자우편 수집 프로그램이나 그 밖의 기술적 장치를 이용하여 무단으로 수집되는 것을 거부하며 …')), ('site_lang.html', '다국어', t_lang), ('site_seo.html', 'SEO', t_seo)]
map_pop = popup('pop-map', '지도 미리보기 · 본사 (서울)', '<div class="map-pv"><div class="map-dummy">iframe 미리보기 영역<br><small>https://map.naver.com/p/entry/place/00000000</small></div></div><p class="fs-xs fc-gray" style="margin-top:8px">오시는길 페이지에서 이 크기(100% × 400px)로 노출 · 모바일은 높이 260px</p>', foot='<button type="button" class="btn-white" data-pop-close>닫기</button>', size='md')
for fn, nm, con in SITE_PAGES:
    body = '<form data-demo data-autosave>\n' + box(nm, con, nopad=False) + '<p class="autosave fs-xs fc-gray"><i class="ti ti-circle-check"></i> 변경하면 바로 저장됩니다</p>\n</form>\n'
    page(fn, nm, 'site', body, h2_small='사이트설정', extra_pop=map_pop if fn == 'site_branch.html' else '')


b_logo = box('로고 · 파비콘', form_table([('로고 (PC)', '<div class="filebox"><input type="text" class="upload-name" readonly value="logo.svg"><label class="btn-white" for="sd1">파일</label><input type="file" id="sd1"></div>', '로고 (모바일)', '<div class="filebox"><input type="text" class="upload-name" readonly value="logo_m.svg"><label class="btn-white" for="sd2">파일</label><input type="file" id="sd2"></div>'), ('푸터 로고', '<div class="filebox"><input type="text" class="upload-name" readonly><label class="btn-white" for="sd3">파일</label><input type="file" id="sd3"></div>', '파비콘', '<div class="filebox"><input type="text" class="upload-name" readonly value="favicon.ico"><label class="btn-white" for="sd4">파일</label><input type="file" id="sd4"></div>')], col2=True))
b_banner = box('메인 배너 (슬라이더)', table(['순서', '이미지 (PC / 모바일)', '제목·문구', '링크', '기간', '사용', ''], [['<i class="ti ti-grip-vertical fc-gray"></i> 1', '<span class="fc-main">main01.jpg</span> / <span class="fc-main">main01_m.jpg</span>', ('이지워크 ERP 출시<span class="sub">홈페이지와 업무를 하나로</span>', 'class="l"'), '/easywork', '상시', '<input type="checkbox" checked>', btn('수정', 'btn-white mini')], ['<i class="ti ti-grip-vertical fc-gray"></i> 2', '<span class="fc-main">main02.jpg</span> / -', ('홈페이지 제작 상담', 'class="l"'), '/contact', '12-01 ~ 12-31', '<input type="checkbox" checked>', btn('수정', 'btn-white mini')]]) + list_btn(btn('+ 배너 추가', 'btn-white small'), '<span class="fs-xs fc-gray">배너 위치(메인 슬라이더·서브 띠배너·사이드)는 스킨이 선언한 자리에만 표시</span>'), '배너 위치: 메인 슬라이더', sel(['메인 슬라이더', '서브 띠배너', '사이드 배너'], 'sm'))
b_popup = box('팝업', table(['제목', '종류', '크기·위치', '기간', '상태', ''], [[('연말 휴무 안내', 'class="l"'), '레이어', '500×400 · 중앙', '12-20 ~ 12-31', badge('예약', 'gray'), btn('수정', 'btn-white mini')], [('이지워크 오픈 이벤트', 'class="l"'), '레이어', '600×500 · 좌상단', '12-01 ~ 12-15', badge('노출중', 'green'), btn('수정', 'btn-white mini')]]) + list_btn(btn('+ 팝업 추가', 'btn-white small'), '<span class="fs-xs fc-gray">"오늘 하루 보지 않기" 기본 · 모바일은 하단 시트로 표시</span>'))
SAVE = '<div class="form-btn"><button type="submit" class="btn-main">저장</button></div>\n'


# 배너 · 팝업 등록 팝업
banner_pop = popup('pop-banner', '배너 등록·수정', '<form data-demo>' + form_table([
    ('배너 위치', sel(['메인 비주얼 (슬라이드)', '메인 중단', '서브 상단', '사이드', '푸터'], 'md'), '순서', inp('', '1', 'xs')),
    ('배너명', inp('', '2027 신년 프로모션', 'md'), '사용', '<div class="chk-group"><label><input type="checkbox" checked> 사용</label><label><input type="checkbox" checked> PC</label><label><input type="checkbox" checked> 모바일</label></div>'),
    ('이미지 (PC)', '<div class="filebox"><input type="text" class="upload-name" readonly value="main_01.jpg"><label class="btn-white" for="bn1">파일</label><input type="file" id="bn1"></div><span class="help">1920×800 권장 · 영상(mp4·유튜브 URL)도 가능</span>', '이미지 (모바일)', '<div class="filebox"><input type="text" class="upload-name" readonly><label class="btn-white" for="bn2">파일</label><input type="file" id="bn2"></div>'),
    ('문구', '<div class="inline">' + inp('', '홈페이지 제작 30일', 'md', '제목') + inp('', '이지워크와 함께', 'md', '부제') + '</div>', '버튼', '<div class="inline">' + inp('', '견적 문의', 'sm', '버튼명') + inp('', '/support/contact', 'md', '링크') + '</div>'),
    ('링크', '<div class="inline">' + inp('', 'https://', 'md') + '<div class="chk-group"><label><input type="radio" name="bw" checked> 본창</label><label><input type="radio" name="bw"> 새창</label></div></div>', '노출 기간', '<div class="inline">' + inp(typ='date', cls='sm') + '<span>~</span>' + inp(typ='date', cls='sm') + '<span class="fs-xs fc-gray">비우면 상시</span></div>'),
    ('언어', '<div class="chk-group"><label><input type="checkbox" checked> 국문</label><label><input type="checkbox"> 영문 (별도 이미지)</label></div>'),
], col2=True) + '</form>', size='md')
popup_pop = popup('pop-popup', '팝업 등록·수정', '<form data-demo>' + form_table([
    ('팝업명', inp('', '연말 휴무 안내', 'md'), '사용', '<div class="chk-group"><label><input type="checkbox" checked> 사용</label><label><input type="checkbox" checked> PC</label><label><input type="checkbox" checked> 모바일</label></div>'),
    ('형식', '<div class="chk-group"><label><input type="radio" name="pt" checked> 레이어</label><label><input type="radio" name="pt"> 윈도우 (새창)</label><label><input type="radio" name="pt"> 상단 띠배너</label></div>', '위치 · 크기', '<div class="inline">' + inp('', '100', 'xs', 'left') + inp('', '100', 'xs', 'top') + inp('', '500', 'xs', 'width') + inp('', '600', 'xs', 'height') + '</div>'),
    ('노출 기간', '<div class="inline">' + inp(typ='date', cls='sm', val='2026-12-24') + '<span>~</span>' + inp(typ='date', cls='sm', val='2027-01-03') + '</div>', '노출 페이지', '<div class="chk-group"><label><input type="radio" name="pp" checked> 메인만</label><label><input type="radio" name="pp"> 전체</label><label><input type="radio" name="pp"> 지정 메뉴</label></div>'),
    ('내용', '<div class="chk-group mb10"><label><input type="radio" name="pc" checked> 이미지</label><label><input type="radio" name="pc"> 에디터</label></div><div class="filebox"><input type="text" class="upload-name" readonly value="popup_holiday.jpg"><label class="btn-white" for="pp1">파일</label><input type="file" id="pp1"></div><textarea style="height:80px;margin-top:6px" placeholder="에디터 선택 시 내용"></textarea>'),
    ('링크', '<div class="inline">' + inp('', '', 'md') + '<div class="chk-group"><label><input type="radio" name="pw" checked> 본창</label><label><input type="radio" name="pw"> 새창</label></div></div>', '닫기 옵션', '<div class="chk-group"><label><input type="checkbox" checked> 오늘 하루 열지 않기</label><label><input type="checkbox"> 다시 보지 않기 (7일)</label></div>'),
], col2=True) + '</form>', size='md')
b_banner = b_banner.replace('class="btn-white small" >+ 배너 추가', 'class="btn-white small" data-pop="#pop-banner">+ 배너 추가').replace('class="btn-white mini" >수정', 'class="btn-white mini" data-pop="#pop-banner">수정')
b_popup = b_popup.replace('class="btn-white small" >+ 팝업 추가', 'class="btn-white small" data-pop="#pop-popup">+ 팝업 추가').replace('class="btn-white mini" >수정', 'class="btn-white mini" data-pop="#pop-popup">수정')
page('site_logo.html', '로고 · 파비콘', 'site', '<form data-demo data-autosave>\n' + b_logo + '<p class="autosave fs-xs fc-gray"><i class="ti ti-circle-check"></i> 변경하면 바로 저장됩니다</p>\n</form>\n', h2_small='디자인관리')
page('site_banner.html', '배너', 'site', b_banner, h2_small='디자인관리', extra_pop=banner_pop)
page('site_popup.html', '팝업', 'site', b_popup, h2_small='디자인관리', extra_pop=popup_pop)



# ---------------- 메뉴·콘텐츠 관리 (메뉴 트리 = 게시판·디자인·링크·프로그램·문의 통합) ----------------
menu_rows = []
TC = {'폴더': 'gray', '디자인': 'blue', '게시판': 'navy', '링크': 'line', '프로그램': 'orange', '문의': 'red', '모듈': 'green'}
for depth, name, en, slug, typ, target, use in [
    (0, '회사소개', 'About', 'company', '폴더', '-', True), (1, '인사말', 'Greeting', 'greeting', '디자인', 'HTML 편집 · 이미지 3', True), (1, '연혁', 'History', 'history', '모듈', '회사 정보 > 연혁', True), (1, '오시는길', 'Location', 'location', '디자인', '지점·연락처 자동 + 지도', True),
    (0, '서비스', 'Service', 'service', '폴더', '-', True), (1, '홈페이지 제작', 'Web', 'web', '디자인', 'HTML 편집', True), (1, '이지워크 ERP', 'EasyWork', 'easywork', '링크', 'https://easywork.kr (새창)', True), (1, '요금표', 'Pricing', 'pricing', '모듈', '서버관리 요금표 (고객 노출)', True),
    (0, '포트폴리오', 'Portfolio', 'portfolio', '모듈', '제안관리 포트폴리오', True),
    (0, '고객센터', 'Support', 'support', '폴더', '-', True), (1, '공지사항', 'Notice', 'notice', '게시판', 'notice · basic · 관리자 쓰기', True), (1, 'FAQ', 'FAQ', 'faq', '게시판', 'faq · custom-faq', True), (1, '견적문의', 'Contact', 'contact', '문의', '견적문의 폼 → ERP 견적관리', True), (1, '원격지원', 'Remote', 'remote', '프로그램', 'skin/program/remote/', False),
]:
    ind = '&nbsp;&nbsp;&nbsp;&nbsp;└ ' if depth else '<i class="ti ti-grip-vertical fc-gray"></i> '
    menu_rows.append([(f'{ind}<b>{name}</b><span class="sub">{en}</span>', 'class="l"'), f'/{slug}', badge(typ, TC[typ]), (target, 'class="l fs-xs"'), '<input type="checkbox"' + (' checked' if use else '') + '>', '<div class="chk-group"><label><input type="checkbox" checked> PC</label><label><input type="checkbox" checked> M</label></div>', btn('편집', 'btn-white mini', attrs='data-pop="#pop-menu"') + (' ' + btn('내용', 'btn-navy mini', attrs='data-pop="#pop-menu"') if typ in ('디자인', '게시판', '문의') else '')])
body = box('메뉴 트리 <small>' + sel(['국문', '영문'], 'xs') + '</small>', table(['메뉴명 / 영문', '슬러그 (URL)', '종류', '내용 · 대상', '사용', '노출', ''], menu_rows) + list_btn(btn('+ 대메뉴 추가', 'btn-main small', attrs='data-pop="#pop-menu"') + btn('+ 하위 추가', 'btn-white small', attrs='data-pop="#pop-menu"') + btn('순서 저장', 'btn-white small'), '<span class="fs-xs fc-gray">드래그로 순서·깊이(3뎁스) · 메뉴를 만들면 종류별로 게시판·HTML 파일·폼이 같이 생성됩니다</span>'), '메뉴·게시판·페이지를 한 트리에서 — 메뉴를 추가하며 종류를 고르면 그 자리에서 게시판 설정·HTML·링크·폼까지 입력')
body += box('메뉴 종류', '<ul class="desc-list" style="padding:12px 16px;font-size:13px;line-height:1.9"><li><b>디자인</b> — HTML 코드·이미지 파일 직접 입력 (인사말·회사소개 같은 정적 페이지). skin/page/슬러그/ 에 파일 생성</li><li><b>링크</b> — 주소 + 본창/새창</li><li><b>게시판</b> — 타입(게시판·갤러리·영상·웹진·커스텀)·스킨·권한을 메뉴 안에서 바로 설정. 같은 게시판을 다른 메뉴에 걸 수도 있음</li><li><b>프로그램</b> — 개발자가 만든 커스텀 프로그램 폴더(skin/program/슬러그/) 연결</li><li><b>문의</b> — 문의 폼 종류 선택 (견적문의·상담·채용…) → 접수는 ERP 견적관리로</li><li><b>모듈</b> — ERP 데이터 출력 (포트폴리오·연혁·요금표·공지)</li><li><b>폴더</b> — 하위만 있는 대메뉴</li></ul>', nopad=True)

m_basic = form_table([
    ('메뉴명', '<div class="inline">' + inp('', '인사말', 'md') + inp('', 'Greeting', 'md', '영문 (다국어 사용 시)') + '</div>'),
    ('슬러그', '<div class="inline"><span class="fc-gray">/company/</span>' + inp('', 'greeting', 'sm') + '</div><span class="help">영문 소문자·숫자·하이픈 · URL이 됨 · 등록 후 변경 시 리다이렉트 자동</span>', '상위 메뉴', sel(['회사소개', '(최상위)', '서비스', '고객센터'], 'md')),
    ('종류', '<div class="chk-group"><label><input type="radio" name="mt" checked> 디자인</label><label><input type="radio" name="mt"> 링크</label><label><input type="radio" name="mt"> 게시판</label><label><input type="radio" name="mt"> 프로그램</label><label><input type="radio" name="mt"> 문의</label><label><input type="radio" name="mt"> 모듈</label><label><input type="radio" name="mt"> 폴더</label></div><span class="help">종류에 따라 아래 "내용" 탭이 바뀝니다</span>'),
    ('노출', '<div class="chk-group"><label><input type="checkbox" checked> 사용</label><label><input type="checkbox" checked> PC</label><label><input type="checkbox" checked> 모바일</label><label><input type="checkbox"> 로그인 회원만</label><label><input type="checkbox"> 메뉴에서 숨김 (URL 직접 접근만)</label></div>'),
    ('서브비주얼', '<div class="filebox"><input type="text" class="upload-name" readonly placeholder="비우면 상위 메뉴 것"><label class="btn-white" for="sm1">파일</label><input type="file" id="sm1"></div>'),
], col2=True)
m_design = form_table([
    ('편집 방식', '<div class="chk-group"><label><input type="radio" name="dm" checked> HTML 코드</label><label><input type="radio" name="dm"> 에디터</label><label><input type="radio" name="dm"> 파일 직접 (skin/page/company/greeting.php)</label></div>'),
    ('HTML', '<textarea style="height:220px;font-family:monospace">&lt;section class="sec1"&gt;\n  &lt;div class="inner"&gt;\n    &lt;h2 class="sec-tit"&gt;인사말&lt;/h2&gt;\n    &lt;div class="sec-con"&gt;\n      &lt;img src="{img:ceo}" alt=""&gt;\n      &lt;p&gt;안녕하세요. (주)이지워크 대표 유양희입니다.&lt;/p&gt;\n    &lt;/div&gt;\n  &lt;/div&gt;\n&lt;/section&gt;</textarea><span class="help">{img:코드} 로 아래 이미지 삽입 · {site:tel} {branch:서울공장:address} 같은 사이트 정보 치환자 사용 가능 · 공통 CSS(.sec1 .inner .sec-tit .sec-con) 적용</span>'),
    ('이미지', table(['코드', '파일', '대체 텍스트', ''], [[inp('', 'ceo', 'xs'), '<div class="filebox"><input type="text" class="upload-name" readonly value="ceo.jpg"><label class="btn-white mini" for="mi1">파일</label><input type="file" id="mi1"></div>', inp('', '대표 사진', 'md'), btn('삭제', 'btn-red-line mini')], [inp('', 'office', 'xs'), '<div class="filebox"><input type="text" class="upload-name" readonly><label class="btn-white mini" for="mi2">파일</label><input type="file" id="mi2"></div>', inp('', '', 'md'), btn('삭제', 'btn-red-line mini')]]) + list_btn(btn('+ 이미지 추가', 'btn-white small'), '')),
    ('영문 콘텐츠', '<div class="inline">' + btn('영문 탭 열기', 'btn-white small') + '<span class="fs-xs fc-gray">언어별로 HTML 따로 · 비우면 국문 표시</span>' + ai_btn('AI 영문 초안') + '</div>'),
])
m_link = form_table([('링크 주소', inp('', 'https://easywork.kr', 'lg')), ('열기', '<div class="chk-group"><label><input type="radio" name="lw" checked> 새창</label><label><input type="radio" name="lw"> 본창</label></div>')])
m_board = form_table([
    ('게시판', '<div class="chk-group"><label><input type="radio" name="bm" checked> 새 게시판 생성</label><label><input type="radio" name="bm"> 기존 게시판 연결</label></div>' + sel(['기존 게시판 선택', 'notice 공지사항', 'faq FAQ', 'free 자유게시판'], 'md')),
    ('코드 · 타입', '<div class="inline">' + inp('', 'notice', 'sm') + sel(['게시판', '갤러리', '영상', '웹진', '커스텀'], 'sm') + sel(['basic', 'basic-line', 'gallery-3', 'gallery-4', 'video-2', 'webzine', 'custom-…'], 'sm') + '</div>'),
    ('권한', '<div class="inline"><span>읽기</span>' + sel(['비회원 포함', '회원', '관리자'], 'sm') + '<span>쓰기</span>' + sel(['관리자', '회원', '비회원 포함'], 'sm') + '<span>댓글</span>' + sel(['회원', '비회원 포함', '사용 안 함'], 'sm') + '</div>'),
    ('분류 · 기능', '<div class="inline">' + inp('', '공지|이벤트', 'md', '분류 (|)') + '<div class="chk-group"><label><input type="checkbox" checked> 첨부</label><label><input type="checkbox"> 비밀글</label><label><input type="checkbox" checked> 에디터</label></div></div>'),
    ('상세 설정', btn('게시판 상세 설정 (필드·썸네일·목록)', 'btn-white small', 'site_board_form.html')),
])
m_program = form_table([('프로그램 폴더', '<div class="inline"><span class="fc-gray">skin/program/</span>' + inp('', 'remote', 'sm') + '<span class="fc-gray">/</span>' + btn('폴더 생성', 'btn-white small') + '</div><span class="help">index.php가 진입점 · 개발자가 자유롭게 구현 · 메뉴·헤더·푸터는 자동 포함</span>'), ('파라미터', inp('', '', 'lg', '프로그램에 넘길 설정값 (key=value, 줄바꿈)')), ('개발자 메모', '<textarea style="height:60px">원격지원 접속 페이지 — 939.co.kr 코드 입력</textarea>')])
m_form = form_table([('폼 종류', sel(['견적문의', '상담신청', '채용지원', '제휴문의', '직접 구성'], 'md')), ('접수 연결', '<div class="chk-group"><label><input type="radio" name="fc" checked> ERP 견적관리로 접수</label><label><input type="radio" name="fc"> 메일만</label></div>'), ('항목', '<div class="chk-group"><label><input type="checkbox" checked> 회사명</label><label><input type="checkbox" checked> 담당자</label><label><input type="checkbox" checked> 연락처</label><label><input type="checkbox" checked> 이메일</label><label><input type="checkbox" checked> 예산</label><label><input type="checkbox" checked> 내용</label><label><input type="checkbox"> 첨부</label><label><input type="checkbox" checked> 개인정보 동의</label></div>'), ('알림', '<div class="chk-group"><label><input type="checkbox" checked> 담당자 알림톡</label><label><input type="checkbox" checked> 접수 확인 메일 (고객)</label><label><input type="checkbox" checked> 스팸 방지</label></div>')])
m_module = form_table([('모듈 페이지', sel(['포트폴리오 (제안관리)', '공지사항 (안내 모듈)', '요금표 (서버관리 · 고객 노출)', '회사 연혁·인증 (회사 정보)', '지점·오시는길 (기본정보)'], 'lg')), ('스킨', '<div class="inline"><span class="fc-gray">skin/module/portfolio/</span>' + sel(['grid-3', 'grid-4', 'list'], 'sm') + '</div>'), ('필터', '<div class="chk-group"><label><input type="checkbox" checked> 업종 탭</label><label><input type="checkbox"> 태그 검색</label></div>')])
m_seo = form_table([('타이틀', inp('', '', 'lg', '비우면 {메뉴명} | {사이트명}')), ('설명', inp('', '', 'lg')), ('OG 이미지', '<div class="filebox"><input type="text" class="upload-name" readonly><label class="btn-white" for="og2">파일</label><input type="file" id="og2"></div>'), ('색인', '<div class="chk-group"><label><input type="checkbox" checked> 검색 허용</label><label><input type="checkbox" checked> sitemap 포함</label></div>')])
menu_pop = popup('pop-menu', '메뉴 편집 · 회사소개 > 인사말', '<form data-demo>' + tabs([('mp1', '기본', m_basic), ('mp2', '내용 · 디자인', m_design), ('mp3', '링크', m_link), ('mp4', '게시판', m_board), ('mp5', '프로그램', m_program), ('mp6', '문의 폼', m_form), ('mp7', '모듈', m_module), ('mp8', 'SEO', m_seo)]) + '</form>', size='lg')
page('site_menu.html', '메뉴·콘텐츠 관리', 'site', body, extra_pop=menu_pop)


body = box('게시판', table(['코드', '게시판명', '종류', '스킨', '읽기 / 쓰기', '글 수', '연결 메뉴', '사용', ''], [[c, (f'<a href="site_board_form.html" class="tit">{n}</a>', 'class="l"'), badge(t, 'line'), sk, f'{r} / {w}', cnt, m, badge('사용', 'green'), btn('설정', 'btn-white mini', 'site_board_form.html')] for c, n, t, sk, r, w, cnt, m in [('notice', '공지사항', '게시판', 'basic', '전체', '관리자', '42', '고객센터 > 공지사항'), ('portfolio', '포트폴리오', '모듈', '(제안관리 포트폴리오)', '전체', '관리자', '186', '포트폴리오'), ('history', '연혁', '커스텀', 'custom-history', '전체', '관리자', '28', '회사소개 > 연혁'), ('faq', 'FAQ', '커스텀', 'custom-faq', '전체', '관리자', '12', '고객센터 > FAQ'), ('free', '자유게시판', '게시판', 'basic', '회원(2)', '회원(2)', '1,204', '-'), ('qna', 'Q&A', '게시판', 'basic', '전체', '회원(2)', '340', '-')]]) + list_btn(btn('+ 게시판 추가', 'btn-main small', 'site_board_form.html'), '<span class="fs-xs fc-gray">게시판·갤러리·FAQ·연혁·시공사례는 전부 같은 엔진 — 필드 정의와 스킨만 다름 (wr_1~wr_10 없음)</span>'), '종류 = 필드 정의 묶음')
body += box('필드 정의 예시 · 연혁', table(['순서', '필드 코드', '필드명', '타입', '필수', '목록 표시'], [['1', 'year', '연도', '숫자', 'Y', 'Y'], ['2', 'month', '월', '숫자', 'N', 'Y'], ['3', 'title', '내용', '텍스트', 'Y', 'Y'], ['4', 'image', '이미지', '파일', 'N', 'N']]) + list_btn(btn('+ 필드 추가', 'btn-white small'), '<span class="fs-xs fc-gray">필드 코드가 컬럼명·스킨 변수명이 됩니다. "wr_3이 뭐였지"가 사라집니다</span>'))
page('site_board.html', '게시판 관리', 'site', body)


body = '<form data-demo>\n' + box('스팸 방지', form_table([('폼 보호', '<div class="chk-group"><label><input type="checkbox" checked> 폼 토큰 (만료 10분)</label><label><input type="checkbox" checked> 허니팟 필드</label><label><input type="checkbox" checked> Cloudflare Turnstile (비회원 글·문의폼)</label></div>'), ('등록 제한', '<div class="inline"><span>IP당</span>' + inp('', '5', 'sm') + '<span>건/분 · 회원당</span>' + inp('', '10', 'sm') + '<span>건/분</span></div>'), ('금지 단어', '<textarea style="height:60px">카지노, 바카라, 토토, viagra</textarea>'), ('링크 포함 글', '<div class="chk-group"><label><input type="radio" name="lk" checked> 비회원은 승인 후 노출</label><label><input type="radio" name="lk"> 차단</label><label><input type="radio" name="lk"> 허용</label></div>')])) + box('차단 IP', table(['IP', '사유', '차단일', '자동', ''], [['185.220.x.x', ('문의폼 1분 40건', 'class="l"'), '12-12', badge('자동', 'gray'), btn('해제', 'btn-white mini')], ['45.155.x.x', ('금지 단어', 'class="l"'), '12-10', badge('자동', 'gray'), btn('해제', 'btn-white mini')]]) + list_btn(btn('+ IP 차단', 'btn-white small'), '<span class="fs-xs fc-gray">그누보드 경로(/bbs/write_update.php)를 안 쓰는 것만으로 자동 스팸의 대부분이 사라집니다</span>')) + '<div class="form-btn"><button type="submit" class="btn-main">저장</button></div>\n</form>\n'
page('site_spam.html', '스팸·차단', 'site', body)

from gen_board_form import board_form
board_form('site_board_form.html', '게시판 등록·수정', 'site')
