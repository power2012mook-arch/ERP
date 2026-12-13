# -*- coding: utf-8 -*-
"""관리자 8부 : 서비스 견적서·거래명세서 (호스팅·도메인·SSL·앱·유지보수) — 현 ERP의 견적서발송 → 거래명세서 → 세금계산서 흐름"""
from gen_common import *

KIND = {'hosting': ('호스팅·도메인', 'navy'), 'ssl': ('SSL', 'line'), 'app': ('앱', 'line'), 'maint': ('유지보수 정액', 'blue'), 'as': ('건별 AS', 'orange')}
DOC = {'est': ('견적서', 'gray'), 'stmt': ('거래명세서', 'navy')}

# ---------------- 목록 ----------------
rows = []
for d in [
    ('SE2026-0212', 'hosting', 'est', '케미코무역', 'chemiko.co.kr', '케미코무역 웹호스팅 & 도메인 연장 견적서', '154,000', '김기태', '12-13 10:20', '열람 12-13', '미결제', '-'),
    ('SE2026-0211', 'maint', 'est', '네패스이엔씨', 'nepesenc.co.kr', '네패스이엔씨 유지보수 견적서', '1,320,000', '김기태', '11-13 14:02', '열람 11-14', '입금 완료', '발행'),
    ('SE2026-0210', 'maint', 'stmt', '네패스이엔씨', 'nepesenc.co.kr', '네패스이엔씨 유지보수 거래명세서 (영수)', '1,320,000', '김기태', '11-20 09:30', '열람 11-20', '입금 완료', '발행'),
    ('SE2026-0209', 'hosting', 'est', '새하늘병원', 'saehaneul.kr', '새하늘병원 웹호스팅 3G 연장 견적서', '264,000', '유양희', '12-10 11:00', '미열람', '카드 결제 완료', '발행'),
    ('SE2026-0208', 'ssl', 'est', '소망스터드용접', 'smstud.com', '소망스터드용접 SSL 인증서 견적서', '110,000', '김기태', '12-08 16:40', '열람 12-09', '미결제', '-'),
    ('SE2026-0207', 'as', 'est', '넥스필', 'nexfil.co.kr', '넥스필 제품페이지 추가 견적서', '165,000', '묵', '12-05 10:10', '열람 12-05', '미결제', '-'),
    ('SE2026-0206', 'app', 'est', '위매드', 'wemadenter.com', '위매드 웹뷰 앱 관리 연장 견적서', '440,000', '김기태', '12-01 09:00', '열람 12-02', '입금 완료', '발행'),
]:
    k, c = KIND[d[1]]; dn, dc = DOC[d[2]]
    pay = badge(d[10], 'green' if '완료' in d[10] else 'orange')
    tax = badge('발행', 'green') if d[11] == '발행' else btn('계산서', 'btn-white mini', 'tax_form.html')
    rows.append([badge(dn, dc), badge(k, c), d[0], (f'<a href="service_estimate_form.html" class="tit">{d[3]}</a><span class="sub">{d[4]}</span>', 'class="l"'), (d[5], 'class="l"'), (d[6], 'class="r"'), d[7], d[8], badge(d[9], 'green' if '열람' in d[9] else 'gray'), pay, tax, btn('보기', 'btn-white mini', '../proposal/estimate.html') + ' ' + btn('재발송', 'btn-white mini') + (' ' + btn('명세서', 'btn-navy mini', 'service_estimate_form.html') if d[2] == 'est' else '')])
inner = search_bar([['문서 전체', '견적서', '거래명세서'], ['종류 전체'] + [v[0] for v in KIND.values()], ['결제 전체', '미결제', '입금 완료', '카드 결제 완료'], ['계산서 전체', '미발행', '발행'], ['담당 전체', '유양희', '김기태', '묵']], '업체명, 도메인, 제목')
inner += list_info(212, '이달 발송 <b>18</b> · 미결제 <b class="fc-red">6</b> · 계산서 미발행 <b>3</b>')
inner += table(['문서', '종류', '번호', '업체 / 사이트', '제목', '금액(VAT 포함)', '발송자', '발송일', '열람', '결제', '계산서', '관리'], rows, check=True)
inner += list_btn(btn('선택 삭제', 'btn-red-line small') + btn('선택 재발송', 'btn-white small') + btn('엑셀', 'btn-white small'), btn('견적서 작성', 'btn-main small', 'service_estimate_form.html'))
inner += paging()
body = stats([('이달 발송', '18', '건', True), ('미결제', '6', '건'), ('이달 입금', '3,410,000', '원'), ('계산서 미발행', '3', '건')])
body += box('서비스 견적서·거래명세서', inner, '호스팅·도메인·SSL·앱·유지보수 연장·건별 작업 — 견적서(링크+PDF) 발송 → 결제·입금 → 거래명세서 → 세금계산서')
for fn, act in [('service_estimate_list.html', 'hosting'), ('maintenance_estimate_list.html', 'maintenance')]:
    page(fn, '견적·명세서', act, body, actions=btn('견적서 작성', 'btn-main', 'service_estimate_form.html'))

# ---------------- 작성 ----------------
head_tbl = form_table([
    ('문서', '<div class="chk-group"><label><input type="radio" name="doc" checked> 견적서</label><label><input type="radio" name="doc"> 거래명세서 (청구)</label><label><input type="radio" name="doc"> 거래명세서 (영수)</label></div>', '번호', '<span class="readonly">SE2026-0212 (자동)</span>'),
    ('종류', sel(['호스팅·도메인', 'SSL', '앱', '유지보수 정액', '건별 AS', '기타'], 'md') + '<span class="help">종류를 고르면 프로젝트의 만료 정보와 요금표에서 항목이 자동으로 채워집니다</span>', '담당', sel(['김기태', '유양희', '묵'])),
    ('프로젝트<span class="req">*</span>', '<div class="inline">' + inp('', 'P2026-0026 케미코무역 · chemiko.co.kr', 'md') + btn('검색', 'btn-white small') + '</div><span class="fs-xs fc-gray">호스팅 1G 2026-12-25 만료 (D-12) · 도메인 chemiko.co.kr 2026-12-25 만료 · 이지워크 대행</span>', '수신', '<div class="inline">' + inp('', '한OO · chemiko@naver.com', 'md') + inp('', '010-1111-2222', 'sm') + '</div>'),
    ('제목', inp('', '케미코무역 웹호스팅 & 도메인 연장 견적서', 'lg'), '공급일자', inp(typ='date', cls='sm', val='2026-12-26') + '<span class="fs-xs fc-gray ml10">명세서·계산서에 사용</span>'),
], col2=True)

items = '''\t<table class="table-list">
\t\t<thead><tr><th style="width:36px">#</th><th style="width:180px">품목 (요금표)</th><th>내용</th><th style="width:130px">기간 · 수량</th><th style="width:100px">단가</th><th style="width:100px">금액</th><th style="width:40px"></th></tr></thead>
\t\t<tbody>
'''
for i, (prod, desc, qty, unit, price, amt) in enumerate([('이지워크 호스팅 1G', '2026-12-26 ~ 2027-12-25 · 디딤 2번', '1', '년', '132,000', '132,000'), ('도메인 (.co.kr)', 'chemiko.co.kr · 2026-12-26 ~ 2027-12-25', '1', '년', '22,000', '22,000')], 1):
    items += f'\t\t<tr><td data-th="#">{i}</td><td data-th="품목">{sel([prod, "이지워크 호스팅 1G", "이지워크 호스팅 2G", "이지워크 호스팅 3G", "도메인 (.co.kr)", "SSL (DV)", "웹뷰 앱 관리", "유지보수 베이직", "유지보수 스탠다드", "서버 이전", "직접 입력"], "full")}</td><td data-th="내용">{inp("", desc, "full")}</td><td data-th="기간·수량"><div class="inline">{inp("", qty, "xs")}{sel([unit, "년", "월", "건", "개"], "xs")}</div></td><td data-th="단가">{inp("", price, "xs")}</td><td data-th="금액" class="r"><b>{amt}</b></td><td>{btn("×", "btn-red-line mini")}</td></tr>\n'
items += '''\t\t</tbody>
\t</table>
\t<div class="list-btn"><div class="left">''' + btn('+ 항목 추가', 'btn-white small') + btn('만료 항목 모두 불러오기', 'btn-white small') + '''</div><div class="right"><div class="inline fs-sm"><span>할인</span>''' + inp('', '0', 'sm') + '''<span>원</span><span class="ml10">부가세</span>''' + sel(['포함 (요금표 기준)', '별도 → 10% 가산'], 'md') + '''</div></div></div>
\t<div class="est-total"><span>공급가 <b>140,000</b></span><span>부가세 <b>14,000</b></span><span>할인 <b>0</b></span><span class="final">합계 <b>154,000원</b></span></div>
'''
mail = form_table([
    ('템플릿', sel(['웹호스팅 & 도메인 견적서', 'SSL 견적서', '앱 관리 견적서', '유지보수 견적서', '건별 작업 견적서', '거래명세서'], 'md') + ' ' + btn('불러오기', 'btn-white small')),
    ('내용', '<div class="mail-frame"><p>안녕하세요. (주)이지워크입니다.<br>요청하신 웹호스팅 &amp; 도메인 견적서를 보내드립니다.</p><textarea style="height:90px">호스팅과 도메인 모두 12월 25일 만료 예정이라 함께 연장 견적을 드립니다. 입금 확인 후 바로 연장 처리되며, 카드 결제도 가능합니다.</textarea><p>검토 후 궁금한 점이 있으시면 담당자에게 연락 부탁드립니다.<br>감사합니다.</p></div><span class="fs-xs fc-gray">앞뒤 문장은 템플릿 고정 · 가운데만 입력</span>'),
    ('안내 문구', '<div class="chk-group"><label><input type="checkbox" checked> 입금 계좌 (국민은행 ••••-••-•••••• (주)이지워크)</label><label><input type="checkbox" checked> 부가세 포함 금액입니다</label><label><input type="checkbox" checked> 100만원 미만은 전액 선불</label><label><input type="checkbox" checked> 만료일 안내</label></div>'),
    ('자동 첨부', '<div class="chk-group"><label><input type="checkbox" checked> 견적서 PDF</label><label><input type="checkbox" checked> 사업자등록증</label><label><input type="checkbox" checked> 통장사본</label></div><span class="fs-xs fc-gray">사업자 관리 > 서류함에서 자동</span>'),
    ('추가 첨부', '<div class="filebox"><input type="text" class="upload-name" readonly><label class="btn-white" for="se-f">파일 선택</label><input type="file" id="se-f" multiple></div>'),
    ('버튼', '<div class="chk-group"><label><input type="checkbox" checked> 카드결제 (PG · 만료 15일 이내 자동 표시)</label><label><input type="checkbox" checked> 견적서 열람 (HTML)</label><label><input type="checkbox" checked> PDF 다운로드</label><label><input type="checkbox"> 마이페이지</label></div>'),
    ('발송', '<div class="chk-group"><label><input type="checkbox" checked> 이메일 (chemiko@naver.com)</label><label><input type="checkbox" checked> 알림톡 (링크)</label><label><input type="checkbox"> 문자</label></div>'),
    ('발송 후', '<div class="chk-group"><label><input type="checkbox" checked> 열람 시 담당자 알림</label><label><input type="checkbox" checked> 입금·결제 확인 시 호스팅·도메인 기간 자동 연장</label><label><input type="checkbox" checked> 결제 완료 시 세금계산서 자동 발행 (팝빌)</label></div>'),
])
hist = table(['일시', '문서', '제목', '발송자', '채널', '열람', '결제', ''], [
    ['2026-12-13 10:20', badge('견적서', 'gray'), ('케미코무역 웹호스팅 & 도메인 연장 견적서', 'class="l"'), '김기태', '이메일·알림톡', badge('열람 12-13 11:02', 'green'), badge('미결제', 'orange'), btn('보기', 'btn-white mini', '../proposal/estimate.html') + ' ' + btn('재발송', 'btn-white mini') + ' ' + btn('삭제', 'btn-red-line mini')],
    ['2025-12-10 09:15', badge('견적서', 'gray'), ('케미코무역 웹호스팅 & 도메인 연장 견적서', 'class="l"'), '김기태', '이메일', badge('열람', 'green'), badge('입금 완료', 'green'), btn('보기', 'btn-white mini', '../proposal/estimate.html')],
    ['2025-12-12 14:00', badge('거래명세서', 'navy'), ('케미코무역 호스팅·도메인 거래명세서 (영수)', 'class="l"'), '김기태', '이메일', badge('열람', 'green'), badge('계산서 발행', 'green'), btn('보기', 'btn-white mini', '../proposal/estimate.html')],
])
body = '<form data-demo>\n' + box('기본 정보', head_tbl) + box('견적 항목', items, '품목을 고르면 요금표 단가 자동 · 직접 입력 가능') + box('내용 · 발송', mail)
body += '<div class="btn-group">' + btn('목록', 'btn-white', 'service_estimate_list.html') + '<button type="submit" class="btn-white">임시저장</button>' + btn('미리보기', 'btn-navy', '../proposal/estimate.html') + btn('PDF', 'btn-white') + '<button type="submit" class="btn-main">견적서 발송</button></div>\n</form>\n'
body += box('이 프로젝트의 견적·명세서 이력', hist, '견적서 → (입금) → 거래명세서 → 세금계산서')
page('service_estimate_form.html', '견적서 작성', 'hosting', body, h2_small='호스팅·도메인·SSL·앱·유지보수')
print('gen_admin_8 done')
