# -*- coding: utf-8 -*-
"""게시판 등록·수정 폼 (사내 게시판 / 홈페이지 게시판 공용) — 타입: 게시판·갤러리·영상·웹진·커스텀 스킨"""
from gen_common import *

def board_form(filename, title, act, internal=False, wrap=None):
    types = '''<div class="type-pick">
		<label class="on"><input type="radio" name="bt" checked><b>게시판</b><span class="pv pv-list"><i></i><i></i><i></i><i></i></span><small>제목 목록 · 공지·자료실</small></label>
		<label><input type="radio" name="bt"><b>갤러리</b><span class="pv pv-gallery"><i></i><i></i><i></i><i></i><i></i><i></i></span><small>썸네일 격자 · 포트폴리오·사진</small></label>
		<label><input type="radio" name="bt"><b>영상</b><span class="pv pv-video"><i></i><i></i><i></i></span><small>유튜브·비메오 URL → 자동 썸네일·플레이어</small></label>
		<label><input type="radio" name="bt"><b>웹진</b><span class="pv pv-webzine"><i></i><i></i><i></i></span><small>좌 사진 · 우 제목·요약 · 뉴스·블로그</small></label>
		<label><input type="radio" name="bt"><b>커스텀</b><span class="pv pv-custom"><i>&lt;/&gt;</i></span><small>개발자 스킨 · skin/board/스킨명/</small></label>
	</div>'''
    skin_tbl = form_table([
        ('스킨', '<div class="inline">' + sel(['basic (기본)', 'basic-line', 'gallery-3', 'gallery-4', 'video-2', 'webzine', 'custom-history (개발자)', 'custom-faq (개발자)'], 'md') + btn('스킨 폴더 열기', 'btn-white small') + btn('+ 스킨 복제', 'btn-white small') + '</div><span class="help">타입을 고르면 그 타입의 스킨만 나옵니다. 스킨 = skin/board/스킨명/ 안의 list · view · write · 저장 처리 파일. 커스텀은 기본 스킨을 복제해서 개발자가 수정</span>'),
        ('목록 열 수', '<div class="chk-group"><label><input type="radio" name="col"> 2</label><label><input type="radio" name="col" checked> 3</label><label><input type="radio" name="col"> 4</label><span class="fs-xs fc-gray ml10">갤러리·영상·웹진만</span></div>', '목록 수', '<div class="inline">' + inp('', '12', 'sm') + '<span>개 / 페이지</span></div>'),
        ('썸네일', '<div class="inline">' + inp('', '600', 'sm') + '<span>×</span>' + inp('', '400', 'sm') + sel(['자르기(cover)', '맞추기(contain)'], 'sm') + '</div><span class="help">갤러리·웹진 — 첫 이미지 자동. 영상은 유튜브·비메오 썸네일 자동</span>', '영상', '<div class="chk-group"><label><input type="checkbox" checked> 유튜브</label><label><input type="checkbox" checked> 비메오</label><label><input type="checkbox"> 직접 업로드(mp4)</label></div>'),
        ('목록 표시', '<div class="chk-group"><label><input type="checkbox" checked> 번호</label><label><input type="checkbox" checked> 분류</label><label><input type="checkbox" checked> 작성자</label><label><input type="checkbox" checked> 날짜</label><label><input type="checkbox" checked> 조회</label><label><input type="checkbox"> 추천</label><label><input type="checkbox" checked> 첨부 아이콘</label><label><input type="checkbox"> 새글 N</label></div>'),
    ], col2=True)
    basic = form_table([
        ('게시판 코드<span class="req">*</span>', inp('', 'notice', 'sm') + '<span class="help">영문 소문자·숫자·밑줄. 테이블명·URL·스킨 변수에 쓰여서 등록 후 변경 불가</span>', '게시판명<span class="req">*</span>', inp('', '공지사항', 'md')),
        ('구분', sel(['공지', '자료', '업무', '커뮤니티'] if internal else ['고객센터', '회사소개', '홍보', '커뮤니티', '기타'], 'sm'), '사용', '<div class="chk-group"><label><input type="checkbox" checked> 사용</label><label><input type="checkbox"> 통합검색 포함</label></div>'),
        ('분류', inp('', '공지|규정|행사', 'lg', '분류명을 | 로 구분 · 비우면 분류 없음'), '정렬', sel(['최신순', '공지 고정 + 최신순', '정렬번호', '조회순'])),
        ('설명', inp('', '', 'lg', '게시판 상단 안내 문구')),
    ] + ([('연결 메뉴', '<div class="inline">' + sel(['(없음)', '고객센터 > 공지사항', '포트폴리오', '회사소개 > 연혁'], 'md') + btn('메뉴 관리', 'btn-white small', 'site_menu.html') + '</div><span class="help">메뉴 관리에서 "게시판" 종류로 연결하면 홈페이지에 노출</span>')] if not internal else [('알림', '<div class="chk-group"><label><input type="checkbox" checked> 새 글 등록 시 전 직원 알림(상단 종)</label><label><input type="checkbox"> 알림톡</label><label><input type="checkbox"> 메일</label></div>')]), col2=True)
    perm_opts = ['전체 직원', '부서장 이상', '관리자', '지정 부서', '지정 직원'] if internal else ['비회원 포함', '회원', '회원 (레벨 2 이상)', '관리자']
    perm = form_table([
        ('목록·읽기', sel(perm_opts, 'md'), '글쓰기', sel(perm_opts[::-1] if internal else ['관리자', '회원 (레벨 2 이상)', '회원', '비회원 포함'], 'md')),
        ('댓글', sel(perm_opts, 'md'), '다운로드', sel(perm_opts, 'md')),
        ('지정 부서·직원', '<div class="inline">' + inp('', '', 'lg', '"지정" 선택 시 — 부서명 또는 직원명 검색') + btn('검색', 'btn-white small') + '</div>') if internal else ('비회원 글쓰기', '<div class="chk-group"><label><input type="checkbox" checked> 이름·비밀번호 필수</label><label><input type="checkbox" checked> 스팸 방지(캡차·속도 제한)</label><label><input type="checkbox"> 관리자 승인 후 노출</label></div>'),
    ], col2=True)
    func = form_table([
        ('기능', '<div class="chk-group"><label><input type="checkbox" checked> 댓글</label><label><input type="checkbox" checked> 첨부파일</label><label><input type="checkbox"> 비밀글</label><label><input type="checkbox"> 추천</label><label><input type="checkbox"> 답글</label><label><input type="checkbox" checked> 에디터</label><label><input type="checkbox"> 링크 2개</label><label><input type="checkbox"> 작성자에게 댓글 알림</label></div>'),
        ('첨부', '<div class="inline"><span>최대</span>' + inp('', '5', 'sm') + '<span>개 ·</span>' + inp('', '20', 'sm') + '<span>MB · 허용</span>' + inp('', 'jpg,png,gif,webp,pdf,hwp,hwpx,doc,docx,xls,xlsx,zip,mp4', 'lg') + '</div>'),
        ('에디터', sel(['기본 에디터', '마크다운', '텍스트만'], 'sm'), '본문 이미지', '<div class="inline"><span>가로 최대</span>' + inp('', '1200', 'sm') + '<span>px 자동 축소 · webp 변환</span></div>'),
        ('페이지당', '<div class="inline">' + inp('', '20', 'sm') + '<span>글 ·</span>' + inp('', '10', 'sm') + '<span>페이지 번호</span></div>', '새글 표시', '<div class="inline">' + inp('', '24', 'sm') + '<span>시간</span></div>'),
    ], col2=True)
    fields = table(['순서', '필드 코드', '필드명', '타입', '필수', '목록 표시', '검색', ''], [[inp('', str(i), 'xs'), inp('', c, 'sm'), inp('', n, 'sm'), sel([t, '텍스트', '숫자', '날짜', '선택', '체크', '파일', '이미지', '영상 URL', '에디터'], 'sm'), '<input type="checkbox"' + (' checked' if r else '') + '>', '<input type="checkbox"' + (' checked' if l else '') + '>', '<input type="checkbox"' + (' checked' if s else '') + '>', btn('삭제', 'btn-red-line mini')] for i, (c, n, t, r, l, s) in enumerate([('subject', '제목', '텍스트', True, True, True), ('content', '내용', '에디터', True, False, True), ('image', '대표 이미지', '이미지', False, True, False), ('video_url', '영상 URL', '영상 URL', False, False, False), ('summary', '요약', '텍스트', False, True, False)], 1)]) + list_btn(btn('+ 필드 추가', 'btn-white small'), '<span class="fs-xs fc-gray">기본 필드(제목·내용·작성자·날짜)는 고정 · 추가 필드 코드가 컬럼명이자 스킨 변수명 — 갤러리는 image, 영상은 video_url, 웹진은 image+summary가 자동 추가</span>')
    body = '<form data-demo>\n' + box('타입', types, '타입이 기본 스킨과 필드를 정합니다') + box('기본 정보', basic) + box('스킨 · 목록', skin_tbl) + box('권한', perm) + box('기능', func) + box('추가 필드', fields)
    body += '<div class="btn-group">' + btn('목록', 'btn-white', 'config_board.html' if internal else 'site_board.html') + btn('미리보기', 'btn-navy') + '<button type="submit" class="btn-main">저장</button>' + btn('삭제', 'btn-red-line') + '</div>\n</form>\n'
    if wrap:
        wrap(filename, title, body)
    else:
        page(filename, title, act, body, h2_small='홈페이지 게시판')
