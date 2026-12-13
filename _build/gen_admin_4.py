# -*- coding: utf-8 -*-
"""관리자 4부 : 전자결재 (코어 고정 모듈)"""
from gen_common import *

def line(names):
    """결재선 표시: 이름(직급) 상태"""
    out = '<div class="step-flow">'
    for i, (n, st, c) in enumerate(names):
        out += f'<span class="{c}">{n}<small style="display:block;font-size:10px;font-weight:400">{st}</small></span>'
        if i < len(names) - 1:
            out += '<i class="fa-regular fa-chevron-right"></i>'
    return out + '</div>'

# ---------------- 결재함 ----------------
rows = [
    [badge('대기', 'red'), 'A2026-0188', badge('휴가', 'blue'), (f'<a href="approval_view.html" class="tit">12/24 연차 신청</a><span class="sub">묵 · 개발팀</span>', 'class="l"'), '묵', '12-12', '1일', line([('묵', '기안', 'done'), ('김기태', '대기', 'on'), ('유양희', '', '')]), badge('긴급', 'red'), btn('결재', 'btn-navy mini', 'approval_view.html')],
    [badge('대기', 'red'), 'A2026-0187', badge('지출결의', 'orange'), (f'<a href="approval_view.html" class="tit">서버 SSD 추가 구매 (380,000원)</a><span class="sub">묵 · 개발팀</span>', 'class="l"'), '묵', '12-11', '2일', line([('묵', '기안', 'done'), ('김기태', '대기', 'on'), ('유양희', '', '')]), '', btn('결재', 'btn-navy mini', 'approval_view.html')],
    [badge('진행', 'blue'), 'A2026-0186', badge('일반', 'gray'), (f'<a href="approval_view.html" class="tit">이지워크 프론트 1차 검수 요청</a><span class="sub">김기태 · 개발팀</span>', 'class="l"'), '김기태', '12-10', '3일', line([('김기태', '기안', 'done'), ('묵', '승인 12-11', 'done'), ('유양희', '대기', 'on')]), '', btn('보기', 'btn-white mini', 'approval_view.html')],
    [badge('완료', 'green'), 'A2026-0185', badge('지출결의', 'orange'), (f'<a href="approval_view.html" class="tit">팝빌 포인트 충전 (110,000원)</a><span class="sub">유양희 · 대표</span>', 'class="l"'), '유양희', '12-05', '0일', line([('유양희', '기안', 'done'), ('유양희', '전결', 'done')]), '', btn('보기', 'btn-white mini', 'approval_view.html')],
    [badge('반려', 'gray'), 'A2026-0184', badge('구매요청', 'line'), (f'<a href="approval_view.html" class="tit">모니터 2대 추가</a><span class="sub">김기태 · 개발팀</span>', 'class="l"'), '김기태', '12-01', '1일', line([('김기태', '기안', 'done'), ('유양희', '반려 12-02', 'on')]), '', btn('보기', 'btn-white mini', 'approval_view.html')],
]
inner = '\t<ul class="tab"><li class="on"><a href="#" data-tab="#ap-wait">결재 대기 (2)</a></li><li><a href="#" data-tab="#ap-ing">진행중 (1)</a></li><li><a href="#" data-tab="#ap-done">완료</a></li><li><a href="#" data-tab="#ap-reject">반려</a></li><li><a href="#" data-tab="#ap-ref">참조 (3)</a></li><li><a href="#" data-tab="#ap-mine">내 상신함 (5)</a></li></ul>\n'
hdr = ['상태', '문서번호', '양식', '제목 / 기안자', '기안자', '기안일', '경과', '결재선', '긴급', '']
inner += '<div class="tab-con on" id="ap-wait">' + search_bar([['양식 전체', '일반', '지출결의', '휴가', '구매요청', '출장'], '|', inp(typ='date', cls='sm'), '<span>~</span>', inp(typ='date', cls='sm')], '제목, 기안자') + table(hdr, rows[:2], check=True) + list_btn(btn('선택 일괄 승인', 'btn-green small'), '') + '</div>\n'
inner += '<div class="tab-con" id="ap-ing">' + table(hdr, rows[2:3]) + '</div>\n'
inner += '<div class="tab-con" id="ap-done">' + table(hdr, rows[3:4]) + paging() + '</div>\n'
inner += '<div class="tab-con" id="ap-reject">' + table(hdr, rows[4:5]) + '</div>\n'
inner += '<div class="tab-con" id="ap-ref">' + table(hdr, rows[2:4]) + '</div>\n'
inner += '<div class="tab-con" id="ap-mine">' + table(hdr, rows[2:5]) + paging() + '</div>\n'
body = stats([('결재 대기', '2', '건', True), ('진행중 (내 기안)', '1', '건'), ('이달 완료', '14', '건'), ('평균 처리', '1.4', '일')]) + '\t<div class="box">\n' + inner + '\t</div>\n'
page('approval_list.html', '결재함', 'approval', body, actions=btn('기안 작성', 'btn-main', 'approval_form.html'))

# ---------------- 기안 작성 ----------------
head = form_table([
    ('양식<span class="req">*</span>', '<div class="inline">' + sel(['지출결의서', '일반 기안', '휴가 신청서', '구매 요청서', '출장 신청서'], 'md') + btn('최근 기안 불러오기', 'btn-white small') + '</div><span class="help">양식을 고르면 아래 항목과 기본 결재선이 바뀝니다 (양식 관리)</span>', '긴급', '<div class="chk-group"><label><input type="radio" name="ug" checked> 보통</label><label><input type="radio" name="ug"> 긴급</label></div>'),
    ('제목<span class="req">*</span>', inp('', '서버 SSD 추가 구매', 'lg')),
    ('기안자', '<span class="readonly">김기태 · 개발팀 과장 · 2026-12-13</span>', '사업자', sel(['(주)이그리프', '이그리프 디자인'], 'sm')),
], col2=True)
lines = '''\t<table class="table-list">
\t\t<thead><tr><th style="width:50px">순서</th><th>결재자</th><th>구분</th><th>직급 · 부서</th><th>대결자</th><th></th></tr></thead>
\t\t<tbody>
\t\t<tr><td data-th="순서">1</td><td data-th="결재자" class="l"><b>김기태</b> (기안)</td><td data-th="구분">''' + badge('기안', 'gray') + '''</td><td data-th="직급 · 부서">과장 · 개발팀</td><td data-th="대결자">-</td><td></td></tr>
\t\t<tr><td data-th="순서">2</td><td data-th="결재자" class="l"><b>묵</b></td><td data-th="구분">''' + sel(['검토', '승인', '합의', '참조'], 'sm') + '''</td><td data-th="직급 · 부서">수석 · 개발팀</td><td data-th="대결자">-</td><td>''' + btn('삭제', 'btn-red-line mini') + '''</td></tr>
\t\t<tr><td data-th="순서">3</td><td data-th="결재자" class="l"><b>유양희</b></td><td data-th="구분">''' + sel(['승인', '검토', '합의', '참조'], 'sm') + '''</td><td data-th="직급 · 부서">대표이사 · 대표</td><td data-th="대결자">-</td><td>''' + btn('삭제', 'btn-red-line mini') + '''</td></tr>
\t\t</tbody>
\t</table>
\t<div class="list-btn"><div class="left">''' + btn('+ 결재자 추가', 'btn-white small', attrs='data-pop="#pop-staff"') + btn('기본 결재선 불러오기', 'btn-white small') + btn('내 결재선 저장', 'btn-white small') + '''</div><div class="right"><span class="fs-xs fc-gray">순차 결재 · "합의"는 같은 순서에 여러 명 · 참조자는 열람만</span></div></div>
'''
content = form_table([
    ('내용', '<textarea style="height:160px">개발 서버 디스크 부족으로 SSD 1TB 추가 구매 요청드립니다. 견적서 첨부.</textarea><span class="help">에디터 영역 (연동 시 교체)</span>'),
    ('참조자', '<div class="inline">' + inp('', '', 'md', '직원 검색') + btn('직원 찾기', 'btn-white small', attrs='data-pop="#pop-staff"') + '</div>'),
    ('첨부', '<div class="filebox"><input type="text" class="upload-name" readonly value="SSD_견적서.pdf"><label class="btn-white" for="fa1">파일 선택</label><input type="file" id="fa1" multiple></div>'),
    ('알림', '<div class="chk-group"><label><input type="checkbox" checked> 시스템 알림</label><label><input type="checkbox" checked> 알림톡</label><label><input type="checkbox"> 이메일</label></div>'),
])
items = '''\t<table class="table-list">
\t\t<thead><tr><th style="width:40px">#</th><th>품명</th><th style="width:100px">수량</th><th style="width:130px">단가</th><th style="width:130px">공급가</th><th style="width:110px">부가세</th><th>비고</th><th style="width:50px"></th></tr></thead>
\t\t<tbody>
\t\t<tr><td data-th="#">1</td><td data-th="품명">''' + inp('', 'SSD 1TB (삼성 990)', 'md') + '''</td><td data-th="수량">''' + inp('', '2') + '''</td><td data-th="단가">''' + inp('', '172,000') + '''</td><td data-th="공급가" class="r"><b>344,000</b></td><td data-th="부가세" class="r">34,400</td><td data-th="비고">''' + inp('', '개발서버·백업서버', 'sm') + '''</td><td>''' + btn('×', 'btn-red-line mini') + '''</td></tr>
\t\t</tbody>
\t</table>
\t<div class="list-btn"><div class="left">''' + btn('+ 항목 추가', 'btn-white small') + '''</div><div class="right"><span class="fs-sm">공급가 <b>344,000</b> · 부가세 <b>34,400</b> · 합계 <b class="fc-main" style="font-size:16px">378,400원</b></span></div></div>
''' + form_table([('지출 계좌', sel(['국민은행 000-000-000000 (주)이그리프'], 'lg')), ('지급 예정일', inp(typ='date', cls='sm', val='2026-12-20')), ('증빙', '<div class="chk-group"><label><input type="radio" name="ev" checked> 세금계산서</label><label><input type="radio" name="ev"> 카드</label><label><input type="radio" name="ev"> 현금영수증</label><label><input type="radio" name="ev"> 없음</label></div>')])
body = '<form data-demo>\n' + box('기안 정보', head) + box('결재선', lines, '양식 기본값 → 수정 가능', badge('지출결의 기본 결재선', 'line')) + box('양식 항목 · 지출결의서', items, '양식별로 다름 (휴가: 기간·구분 / 구매: 품목 / 출장: 일정·경비)') + box('본문 · 첨부', content) + '<div class="btn-group">' + btn('목록', 'btn-white', 'approval_list.html') + '<button type="submit" class="btn-white">임시 저장</button><button type="submit" class="btn-main">상신</button></div>\n</form>\n'
staff_pop = popup('pop-staff', '직원 찾기', search_bar([['부서 전체', '대표', '기획팀', '디자인팀', '개발팀']], '이름, 아이디') + table(['이름', '부서', '직급', '직책', '상태', ''], [['유양희', '대표', '대표이사', '-', badge('재직', 'green'), btn('선택', 'btn-main mini')], ['묵', '개발팀', '수석', '팀장', badge('재직', 'green'), btn('선택', 'btn-main mini')], ['김기태', '개발팀', '과장', '-', badge('재직', 'green'), btn('선택', 'btn-main mini')]]), foot='<button type="button" class="btn-white" data-pop-close>닫기</button>', size='sm')
page('approval_form.html', '기안 작성', 'approval', body, extra_pop=staff_pop)

# ---------------- 기안 보기 ----------------
vh = '''\t<div class="box">
\t\t<div class="view-head">
\t\t\t<div class="inline mb10">''' + badge('진행', 'blue') + badge('지출결의', 'orange') + badge('긴급', 'red') + '''<span class="fc-gray fs-xs">A2026-0187 · 기안 2026-12-11 10:20 · (주)이그리프</span></div>
\t\t\t<h3>서버 SSD 추가 구매 (380,000원)</h3>
\t\t\t<div class="meta"><span><b>기안자</b> 묵 · 개발팀 수석</span><span><b>참조</b> 김기태</span><span><b>경과</b> 2일 (기한 3일)</span></div>
\t\t</div>
\t\t<div class="box-body">''' + line([('묵', '기안 12-11 10:20', 'done'), ('김기태', '검토 대기', 'on'), ('유양희', '승인', '')]) + '''</div>
\t</div>
'''
doc = '<div class="view-content"><p>개발 서버 디스크 부족으로 SSD 1TB 추가 구매 요청드립니다. 견적서 첨부.</p></div>' + table(['#', '품명', '수량', '단가', '공급가', '부가세', '비고'], [['1', ('SSD 1TB (삼성 990)', 'class="l"'), '2', ('172,000', 'class="r"'), ('344,000', 'class="r"'), ('34,400', 'class="r"'), ('개발서버·백업서버', 'class="l"')]]) + '<div class="list-btn"><div class="left"></div><div class="right"><span class="fs-sm">합계 <b class="fc-main" style="font-size:16px">378,400원</b> · 지급 예정 12-20 · 세금계산서</span></div></div><div class="view-file"><b>첨부</b> <a href="#"><i class="fa-regular fa-file"></i> SSD_견적서.pdf</a></div>'
hist = '<ul class="timeline" style="padding:16px"><li><span class="date">12-11 10:20</span><span class="dot"><i></i></span><span class="txt"><b>묵 — 기안 상신</b><small>알림톡 발송: 김기태</small></span></li><li><span class="date">12-11 10:35</span><span class="dot"><i></i></span><span class="txt"><b>김기태 — 열람</b></span></li><li><span class="date">-</span><span class="dot"><i></i></span><span class="txt"><b class="fc-gray">유양희 — 승인 대기</b></span></li></ul>'
act = box('결재 처리', form_table([('의견', '<textarea style="height:70px" placeholder="승인·반려 의견 (반려 시 필수)"></textarea>'), ('자주 쓰는 의견', '<div class="inline">' + sel(['선택', '확인했습니다', '검토 후 승인합니다', '증빙 보완 후 재상신 바랍니다'], 'md') + '</div>'), ('처리', '<div class="inline">' + btn('승인', 'btn-green') + btn('반려', 'btn-red') + btn('보류', 'btn-white') + btn('대결 지정', 'btn-white') + '</div><span class="help">보류는 기한을 멈추고, 반려는 기안자에게 돌아갑니다. 대결은 부재 시 다른 결재자에게 넘깁니다.</span>')]), '김기태 · 검토 차례')
cmt = box('코멘트', '<ul class="comment-list"><li><span class="who">묵<small>기안자</small></span><span>백업 서버도 같이 교체하려고 2개로 잡았습니다.</span><span class="date">12-11 10:22</span></li></ul><form class="comment-write" data-demo><textarea placeholder="코멘트"></textarea><button type="submit" class="btn-navy">등록</button></form>')
body = vh + '<div class="grid-side"><div>' + box('기안 내용', doc) + act + cmt + '</div><div>' + box('진행 이력', hist) + box('문서 정보', form_table([('문서번호', 'A2026-0187'), ('양식', '지출결의서 v2'), ('결재 기한', '2026-12-14 (D-1)'), ('사업자', '(주)이그리프'), ('연결', '-'), ('출력', btn('PDF', 'btn-white mini') + ' ' + btn('인쇄', 'btn-white mini'))])) + '</div></div><div class="btn-group">' + btn('목록', 'btn-white', 'approval_list.html') + btn('수정 (기안자, 대기 중만)', 'btn-white', 'approval_form.html') + btn('상신 취소', 'btn-red-line') + '</div>\n'
page('approval_view.html', '기안 보기', 'approval', body)

# ---------------- 양식 관리 ----------------
rows = [
    ['1', 'general', ('일반 기안', 'class="l"'), '제목·본문·첨부', '기안자 → 팀장 → 대표', '3일', '42', badge('사용', 'green'), btn('편집', 'btn-white mini')],
    ['2', 'expense', ('지출결의서', 'class="l"'), '품목표(품명·수량·단가·부가세)·지출계좌·지급일·증빙', '기안자 → 팀장 → 대표 (30만 이하 팀장 전결)', '3일', '118', badge('사용', 'green'), btn('편집', 'btn-white mini')],
    ['3', 'leave', ('휴가 신청서', 'class="l"'), '구분(연차·반차·병가·경조)·기간·사유 → 연차 자동 차감', '기안자 → 대표', '1일', '63', badge('사용', 'green'), btn('편집', 'btn-white mini')],
    ['4', 'purchase', ('구매 요청서', 'class="l"'), '품목표·납품처·희망일', '기안자 → 팀장 → 대표', '5일', '9', badge('사용', 'green'), btn('편집', 'btn-white mini')],
    ['5', 'trip', ('출장 신청서', 'class="l"'), '일정·장소·목적·예상경비', '기안자 → 대표', '2일', '4', badge('사용', 'green'), btn('편집', 'btn-white mini')],
    ['6', 'stock', ('재고 요청서', 'class="l"'), '품목·수량', '-', '-', '0', badge('미사용', 'gray'), btn('편집', 'btn-white mini')],
]
body = box('결재 양식', table(['순서', '코드', '양식명', '항목 구성', '기본 결재선', '기한', '사용 건수', '사용', ''], rows) + list_btn(btn('+ 양식 추가', 'btn-main small', attrs='data-pop="#pop-tpl"'), '<span class="fs-xs fc-gray">양식 = 항목 정의 + 기본 결재선 + 처리 기한 · 휴가 양식은 승인 시 연차 자동 차감(인사 연동)</span>'), '업종별 모듈이 자기 양식을 추가 등록할 수 있음')
tpl_pop = popup('pop-tpl', '양식 편집 · 지출결의서', form_table([('코드 / 양식명', '<div class="inline">' + inp('', 'expense', 'sm') + inp('', '지출결의서', 'md') + '</div>'), ('항목 블록', '<div class="chk-group" style="flex-direction:column;align-items:flex-start"><label><input type="checkbox" checked disabled> 제목·본문·첨부 (기본)</label><label><input type="checkbox" checked> 품목표 (품명·수량·단가·부가세 자동)</label><label><input type="checkbox" checked> 지출 계좌·지급 예정일·증빙</label><label><input type="checkbox"> 기간 (시작~종료)</label><label><input type="checkbox"> 휴가 구분 + 연차 차감</label><label><input type="checkbox"> 장소·목적</label><label><input type="checkbox"> 연결 (프로젝트·고객)</label></div><span class="help">블록 조합으로 양식을 만듭니다. 자유 필드가 필요하면 "추가 필드"에서 이름·타입 지정</span>'), ('추가 필드', '<div class="inline">' + inp('', '', 'sm', '필드명') + sel(['텍스트', '숫자', '날짜', '선택'], 'sm') + btn('+', 'btn-white small') + '</div>'), ('기본 결재선', '<div class="inline">' + sel(['기안자 → 팀장 → 대표', '기안자 → 대표', '직접 지정'], 'md') + btn('결재선 관리', 'btn-white small', 'approval_line.html') + '</div>'), ('전결 규칙', '<div class="inline"><span>합계</span>' + inp('', '300,000', 'sm') + '<span>원 이하 →</span>' + sel(['팀장 전결', '없음'], 'sm') + '</div>'), ('처리 기한', '<div class="inline">' + inp('', '3', 'sm') + '<span>영업일 · 초과 시 결재자 재알림</span></div>'), ('사용', '<div class="chk-group"><label><input type="checkbox" checked> 사용</label></div>')]))
page('approval_template.html', '양식 관리', 'approval', body, extra_pop=tpl_pop)

# ---------------- 결재선 관리 ----------------
body = box('기본 결재선', table(['이름', '적용 양식', '적용 부서', '결재 순서', '사용', ''], [
    [('기본 (팀장→대표)', 'class="l"'), '일반·지출·구매', '전체', line([('기안자', '', 'done'), ('소속 팀장', '검토', 'done'), ('대표', '승인', 'done')]), badge('사용', 'green'), btn('편집', 'btn-white mini')],
    [('대표 직결', 'class="l"'), '휴가·출장', '전체', line([('기안자', '', 'done'), ('대표', '승인', 'done')]), badge('사용', 'green'), btn('편집', 'btn-white mini')],
    [('개발팀 합의', 'class="l"'), '구매', '개발팀', line([('기안자', '', 'done'), ('묵 + 김기태', '합의', 'done'), ('대표', '승인', 'done')]), badge('사용', 'green'), btn('편집', 'btn-white mini')],
]) + list_btn(btn('+ 결재선 추가', 'btn-main small'), '<span class="fs-xs fc-gray">"소속 팀장"처럼 역할로 지정하면 기안자 부서에 따라 사람이 자동으로 정해집니다 (부서·직책 기준)</span>'), '양식·부서 조합으로 자동 선택')
body += box('대결자 (부재 시 대리 결재)', table(['결재자', '대결자', '기간', '사유', '상태', ''], [[('유양희', 'class="l"'), '묵', '2026-12-24 ~ 2026-12-26', ('휴가', 'class="l"'), badge('예정', 'gray'), btn('삭제', 'btn-red-line mini')]]) + list_btn(btn('+ 대결 지정', 'btn-white small'), '<span class="fs-xs fc-gray">기간 중 들어오는 결재는 대결자에게 자동 전달 · 원 결재자에게 참조</span>'))
body += box('직원별 개인 결재선', table(['직원', '저장한 결재선', '마지막 사용', ''], [[('김기태', 'class="l"'), '지출: 묵 → 유양희', '12-11', btn('보기', 'btn-white mini')], [('묵', 'class="l"'), '구매: 김기태(합의) → 유양희', '12-11', btn('보기', 'btn-white mini')]]), '기안 작성 때 "내 결재선 저장"한 것')
page('approval_line.html', '결재선 관리', 'approval', body)

# ---------------- 결재 설정 ----------------
body = '<form data-demo>\n' + box('기본', form_table([('문서번호 형식', '<div class="inline">' + inp('', 'A{YYYY}-{0000}', 'md') + '<span>→ A2026-0188</span></div>'), ('기본 처리 기한', '<div class="inline">' + inp('', '3', 'sm') + '<span>영업일 (양식별로 다르게 가능)</span></div>'), ('기한 초과', '<div class="chk-group"><label><input type="checkbox" checked> 결재자 재알림 (매일 09:00)</label><label><input type="checkbox"> 상위 결재자에게 알림</label></div>'), ('상신 취소', '<div class="chk-group"><label><input type="radio" name="cx" checked> 첫 결재 전까지</label><label><input type="radio" name="cx"> 언제든 (이력 남김)</label></div>'), ('반려 후', '<div class="chk-group"><label><input type="radio" name="rj" checked> 수정 후 재상신 (같은 번호)</label><label><input type="radio" name="rj"> 새 기안</label></div>')])) + box('알림', form_table([('결재 요청', '<div class="chk-group"><label><input type="checkbox" checked> 시스템 알림</label><label><input type="checkbox" checked> 알림톡</label><label><input type="checkbox"> 이메일</label></div>'), ('결과 (승인·반려)', '<div class="chk-group"><label><input type="checkbox" checked> 기안자 시스템 알림</label><label><input type="checkbox" checked> 알림톡</label></div>'), ('긴급 기안', '<div class="chk-group"><label><input type="checkbox" checked> 알림톡 즉시 + 1시간 후 재알림</label></div>')])) + box('연동', form_table([('휴가 승인 시', '<div class="chk-group"><label><input type="checkbox" checked> 연차 자동 차감 (인사·연차)</label><label><input type="checkbox" checked> 회사 일정에 표시</label></div>'), ('지출 승인 시', '<div class="chk-group"><label><input type="checkbox"> 입금 장부에 지출 예정 등록</label></div>'), ('문서 보관', '<div class="inline">' + sel(['5년', '3년', '영구'], 'sm') + '<span>완료 문서 PDF 보관 · 백업 대상</span></div>')])) + '<div class="btn-group"><button type="submit" class="btn-main">저장</button></div>\n</form>\n'
page('approval_config.html', '결재 설정', 'approval', body)
