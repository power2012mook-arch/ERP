# ---------------- 청구 관리 (고객 요청 → 관리자 청구 등록 → 장부 미수 → 입금 매칭) ----------------
bst = {'미입금': 'orange', '부분 입금': 'blue', '입금 완료': 'green', '카드 결제': 'green', '취소': 'gray'}
brow = []
for d in [
    ('B2026-0188', '네패스이엔씨', '유지보수 12월 1,320,000 + SSL 갱신 110,000', '1,430,000', '12-13', '12-20', '고객 요청', '미입금', '', '이메일·알림톡', '청구 시'),
    ('B2026-0187', '의료법인 XYZ', '홈페이지 잔금 3,300,000', '3,300,000', '11-27', '12-04', '관리자', '미입금', '', '이메일', '입금 시'),
    ('B2026-0186', '대한학원', '호스팅 1G 132,000 + 도메인 22,000', '154,000', '12-10', '12-24', '만료 자동', '부분 입금', '132,000 · 12-13 09:12 · 홍길동', '알림톡', '입금 시'),
    ('B2026-0185', '한빛교육(주)', '홈페이지 중도금 2,904,000', '2,904,000', '12-05', '12-12', '관리자', '입금 완료', '2,904,000 · 12-13 10:40 · 한빛교육(주)', '이메일·알림톡', '청구 시'),
    ('B2026-0184', '새하늘병원', '호스팅 3G 264,000', '264,000', '12-01', '12-15', '만료 자동', '카드 결제', '264,000 · 12-10 15:22 · 토스 (카드)', '알림톡', '결제 시 자동'),
    ('B2026-0183', '소망스터드용접', 'SSL 1년 110,000', '110,000', '12-08', '12-22', '고객 요청', '미입금', '', '이메일', '입금 시'),
]:
    brow.append([badge(d[7], bst[d[7]]), d[0], (f'<a href="billing_form.html" class="tit">{d[1]}</a><span class="sub">{d[2]}</span>', 'class="l"'), (d[3], 'class="r fw-b"'), d[4], (d[5], 'class="fc-red fw-b"' if d[7] == '미입금' and d[5] < '12-13' else ''), badge(d[6], 'line' if d[6] != '고객 요청' else 'navy'), (d[8] or '-', 'class="l fs-xs"'), d[9], (badge('발행', 'green') if d[10] == '청구 시' or d[7] in ('입금 완료',) else (badge('카드전표', 'gray') if d[7] == '카드 결제' else btn('청구 계산서 발행', 'btn-white mini', 'tax_form.html'))), btn('보기', 'btn-white mini', 'billing_form.html') + ' ' + (btn('입금 등록', 'btn-navy mini', attrs='data-pop="#pop-deposit"') if d[7] in ('미입금', '부분 입금') else '')])
inner = search_bar([['상태 전체'] + list(bst), ['등록 경로', '고객 요청', '관리자', '만료 자동'], ['항목 전체', '프로젝트', '유지보수', '호스팅', '도메인', 'SSL', '앱', '건별 AS', '기타'], '|', inp(typ='date', cls='sm', val='2026-12-01'), '<span>~</span>', inp(typ='date', cls='sm', val='2026-12-31')], '고객, 청구번호, 내용')
inner += list_info(188, '미입금 <b class="fc-red">4,840,000</b> · 기한 경과 <b class="fc-red">1</b>건 · 고객 요청 대기 <b>2</b>건')
inner += table(['상태', '청구번호', '고객 / 청구 항목', '청구액', '청구일', '기한', '등록', '입금 기록 (금액 · 일시 · 입금자)', '발송', '계산서', '관리'], brow, check=True)
inner += list_btn(btn('선택 독촉 안내', 'btn-red-line small') + btn('엑셀', 'btn-white small'), btn('청구 등록', 'btn-main small', 'billing_form.html'))
inner += paging()
ITEM_TBL = '<table class="table-list"><thead><tr><th style="width:30px"></th><th>구분</th><th>내용</th><th style="width:100px">청구액</th><th style="width:100px">배분</th></tr></thead><tbody>{rows}</tbody></table><div class="est-total"><span>입금 <b>{a}</b></span><span>배분 <b>{b}</b></span><span class="final">잔액 <b>{c}</b></span></div>'
def item_row(chk, kind, kc, desc, amt, alloc):
    return '<tr><td><input type="checkbox"' + (' checked' if chk else '') + '></td><td data-th="구분">' + badge(kind, kc) + '</td><td data-th="내용" class="l">' + desc + '</td><td data-th="청구액" class="r">' + amt + '</td><td data-th="배분">' + inp('', alloc, 'xs') + '</td></tr>'
deposit = popup('pop-deposit', '입금 등록 · B2026-0188 네패스이엔씨 (청구 1,430,000)', '<form data-demo>' + form_table([
    ('입금 출처', '<div class="chk-group"><label><input type="radio" name="src" checked> 계좌 내역에서 선택 (팝빌)</label><label><input type="radio" name="src"> 직접 입력</label></div>' + sel(['12-13 14:02 · 네패스이엔씨 · 1,430,000 · 국민', '12-13 11:30 · 홍길동 · 132,000 · 국민', '12-12 17:10 · (주)케미코 · 1,452,000 · 기업'], 'lg')),
    ('입금액', '<div class="inline">' + inp('', '1,430,000', 'sm') + '<span>원</span></div>', '입금일시', '<div class="inline">' + inp(typ='date', cls='sm', val='2026-12-13') + inp('', '14:02', 'xs') + '</div>'),
    ('입금자명', inp('', '네패스이엔씨', 'md'), '계좌', sel(['국민은행 (주)이지워크', '기업은행 (주)이지워크'], 'md')),
    ('입금 항목 <small class="fc-gray">동시 체크</small>', ITEM_TBL.format(rows=item_row(True, '유지보수', 'blue', '정액 스탠다드 12월 · 네패스이엔씨', '1,320,000', '1,320,000') + item_row(True, 'SSL', 'line', 'nepesenc.co.kr SSL 1년 갱신', '110,000', '110,000'), a='1,430,000', b='1,430,000', c='0') + '<span class="help">한 번 입금이 여러 항목(유지보수+SSL, 프로젝트 잔금+호스팅…)에 걸칠 수 있어 항목마다 체크·배분 금액 입력. 부족하면 "부분 입금", 남으면 다음 청구에 선수금으로</span>'),
    ('입금 후 처리', '<div class="chk-group"><label><input type="checkbox" checked> 유지보수 12월 → 입금 완료</label><label><input type="checkbox" checked> SSL 기간 1년 연장</label><label><input type="checkbox" checked> 세금계산서 발행 (팝빌)</label><label><input type="checkbox" checked> 고객 입금 확인 알림톡</label></div>'),
    ('메모', inp('', '', 'lg')),
], col2=True) + '</form>', foot='<button type="button" class="btn-white" data-pop-close>닫기</button><button type="button" class="btn-main">입금 등록</button>', size='lg')
page('billing_list.html', '청구 관리', 'tax', stats([('미입금 청구', '4,840,000', '원', True), ('기한 경과', '1', '건'), ('고객 요청 대기', '2', '건'), ('이달 입금 완료', '14', '건')]) + box('청구 목록', inner, '고객이 마이페이지에서 "청구서 요청" → 관리자가 청구 등록(장부 미수) → 무통장 입금은 팝빌 계좌 수집으로 자동 매칭, 카드는 PG에서 자동 · 입금 시 금액·일시·입금자명 기록'), actions=btn('청구 등록', 'btn-main', 'billing_form.html'), extra_pop=deposit)

# 청구 등록·상세
bhead = form_table([
    ('청구번호', '<span class="readonly">B2026-0188 (자동)</span>', '등록 경로', badge('고객 요청', 'navy') + ' <span class="fs-xs fc-gray">12-12 마이페이지 "유지보수 12월 + SSL 청구서 요청"</span>'),
    ('고객<span class="req">*</span>', '<div class="inline">' + inp('', '네패스이엔씨 · 123-45-67890', 'md') + btn('검색', 'btn-white small') + '</div>', '담당', sel(['김기태', '유양희'])),
    ('청구일', inp(typ='date', cls='sm', val='2026-12-13'), '입금 기한', inp(typ='date', cls='sm', val='2026-12-20')),
    ('결제 수단', '<div class="chk-group"><label><input type="checkbox" checked> 무통장 (국민은행 (주)이지워크)</label><label><input type="checkbox" checked> 카드 (토스)</label></div>', '세금계산서', '<div class="chk-group"><label><input type="radio" name="tx" checked> 청구 시 발행 (청구)</label><label><input type="radio" name="tx"> 입금 시 발행 (영수)</label><label><input type="radio" name="tx"> 발행 안 함</label></div>'),
], col2=True)
bitems = '\t<table class="table-list">\n\t\t<thead><tr><th style="width:36px">#</th><th style="width:130px">구분</th><th>연결 건</th><th>내용</th><th style="width:110px">금액</th><th style="width:40px"></th></tr></thead>\n\t\t<tbody>\n'
for i, (k, r, c, a) in enumerate([('유지보수', 'M2026-0021 정액 스탠다드', '12월분', '1,320,000'), ('SSL', 'nepesenc.co.kr', '1년 갱신 2026-12-20 ~ 2027-12-19', '110,000')], 1):
    bitems += f'\t\t<tr><td data-th="#">{i}</td><td data-th="구분">{sel([k, "프로젝트 계약금", "프로젝트 중도금", "프로젝트 잔금", "유지보수", "호스팅", "도메인", "SSL", "앱", "건별 AS", "기타"], "full")}</td><td data-th="연결 건"><div class="inline">{inp("", r, "full")}{btn("검색", "btn-white mini")}</div></td><td data-th="내용">{inp("", c, "full")}</td><td data-th="금액">{inp("", a, "xs")}</td><td>{btn("×", "btn-red-line mini")}</td></tr>\n'
bitems += '\t\t</tbody>\n\t</table>\n\t<div class="list-btn"><div class="left">' + btn('+ 항목 추가', 'btn-white small') + btn('미청구 건 불러오기', 'btn-white small') + '</div><div class="right fs-xs fc-gray">"미청구 건" = 이 고객의 만료 예정·완료된 요청·잔금 중 아직 청구 안 된 것</div></div>\n\t<div class="est-total"><span>공급가 <b>1,300,000</b></span><span>부가세 <b>130,000</b></span><span class="final">청구액 <b>1,430,000원</b></span></div>\n'
bsend = form_table([
    ('청구서', '<div class="chk-group"><label><input type="checkbox" checked> 청구서 열람 링크 (HTML)</label><label><input type="checkbox" checked> PDF</label><label><input type="checkbox" checked> 카드결제 버튼</label></div>'),
    ('발송', '<div class="chk-group"><label><input type="checkbox" checked> 이메일 (tax@nepesenc.co.kr)</label><label><input type="checkbox" checked> 알림톡 (010-2222-3333)</label><label><input type="checkbox"> 문자</label></div>'),
    ('독촉', '<div class="inline"><span>기한</span>' + inp('', '3', 'xs') + '<span>일 후 미입금 시 자동 안내 · 최대</span>' + inp('', '3', 'xs') + '<span>회</span></div>'),
    ('메모', inp('', '', 'lg')),
])
bdep = table(['입금일시', '출처', '입금자명', '입금액', '배분', '계좌', ''], [['-', '-', '-', ('0', 'class="r"'), '-', '-', btn('입금 등록', 'btn-navy mini', attrs='data-pop="#pop-deposit"')]]) + list_btn('', '<span class="fs-xs fc-gray">입금이 들어오면 팝빌 계좌 수집에서 자동 매칭 제안 · 카드는 PG 승인 즉시 기록</span>')
body = '<form data-demo>\n' + box('청구 정보', bhead) + box('청구 항목', bitems, '한 청구에 여러 항목 — 입금 시 항목별로 체크') + box('청구서 · 발송', bsend) + '<div class="btn-group">' + btn('목록', 'btn-white', 'billing_list.html') + '<button type="submit" class="btn-white">임시저장</button>' + btn('미리보기', 'btn-navy', '../proposal/estimate.html') + '<button type="submit" class="btn-main">청구 등록 · 발송</button></div>\n</form>\n' + box('입금 기록', bdep)
page('billing_form.html', '청구 등록', 'tax', body, extra_pop=deposit)

# ---------------- 입금 장부 (매출 원장 : 계좌·카드·직접입력 전부) ----------------
rows = [
    ['2026-12-13 14:02', badge('계좌·팝빌', 'navy'), ('네패스이엔씨', 'class="l"'), ('1,430,000', 'class="r fw-b"'), ('<a href="billing_form.html" class="fc-main">B2026-0188</a> ' + badge('유지보수', 'blue') + badge('SSL', 'line'), 'class="l"'), badge('자동매칭', 'green'), badge('발행', 'green') + ' ' + btn('보기', 'btn-white mini', 'tax_list.html'), ('-', 'class="l"'), btn('수정', 'btn-white mini', attrs='data-pop="#pop-match"')],
    ['2026-12-13 10:40', badge('계좌·팝빌', 'navy'), ('한빛교육(주)', 'class="l"'), ('2,904,000', 'class="r fw-b"'), ('<a href="billing_form.html" class="fc-main">B2026-0185</a> ' + badge('프로젝트 중도금', 'blue'), 'class="l"'), badge('자동매칭', 'green'), badge('청구 시 발행', 'green') + ' ' + btn('보기', 'btn-white mini', 'tax_list.html'), ('-', 'class="l"'), btn('수정', 'btn-white mini', attrs='data-pop="#pop-match"')],
    ['2026-12-13 09:12', badge('계좌·팝빌', 'navy'), ('홍길동', 'class="l"'), ('132,000', 'class="r fw-b"'), ('<span class="fc-red">미분류</span> → B2026-0186 대한학원 호스팅 132,000 ' + badge('자동제안', 'orange'), 'class="l"'), badge('미분류', 'red'), '<span class="fs-xs fc-gray">분류 후</span>', ('입금자명 상이', 'class="l"'), btn('분류', 'btn-navy mini', attrs='data-pop="#pop-match"')],
    ['2026-12-12 17:10', badge('계좌·팝빌', 'navy'), ('(주)케미코무역', 'class="l"'), ('1,452,000', 'class="r fw-b"'), ('<a href="billing_form.html" class="fc-main">B2026-0180</a> ' + badge('프로젝트 잔금', 'blue'), 'class="l"'), badge('수동', 'blue'), badge('발행', 'green') + ' ' + btn('보기', 'btn-white mini', 'tax_list.html'), ('-', 'class="l"'), btn('수정', 'btn-white mini', attrs='data-pop="#pop-match"')],
    ['2026-12-10 15:22', badge('카드·토스', 'green'), ('새하늘병원', 'class="l"'), ('264,000', 'class="r fw-b"'), ('<a href="billing_form.html" class="fc-main">B2026-0184</a> ' + badge('호스팅', 'line'), 'class="l"'), badge('PG 자동', 'green'), badge('카드전표', 'gray') + ' ' + btn('현금영수증', 'btn-white mini'), ('승인 12345678', 'class="l"'), btn('보기', 'btn-white mini')],
    ['2026-12-10 11:00', badge('직접 입력', 'gray'), ('소망스터드', 'class="l"'), ('121,000', 'class="r fw-b"'), ('<a href="billing_form.html" class="fc-main">B2026-0179</a> ' + badge('SSL', 'line'), 'class="l"'), badge('수동', 'blue'), btn('계산서 발행', 'btn-navy mini', 'tax_form.html') + ' ' + btn('현금영수증', 'btn-white mini'), ('현금 수령', 'class="l"'), btn('수정', 'btn-white mini', attrs='data-pop="#pop-match"')],
    ['2026-12-09 16:30', badge('계좌·팝빌', 'navy'), ('(주)이지워크', 'class="l"'), ('-330,000', 'class="r fw-b fc-red"'), (badge('환불', 'red') + ' 위매드 앱 관리 취소', 'class="l"'), badge('수동', 'blue'), btn('수정계산서', 'btn-red-line mini', 'tax_form.html'), ('-', 'class="l"'), btn('수정', 'btn-white mini')],
]
inner = search_bar([['출처 전체', '계좌·팝빌', '카드·PG', '직접 입력'], ['계좌 전체', '국민은행', '기업은행'], ['분류 전체', '자동매칭', 'PG 자동', '수동', '미분류'], ['계산서 전체', '발행', '미발행', '대기', '카드전표'], '|', inp(typ='date', cls='sm', val='2026-12-01'), '<span>~</span>', inp(typ='date', cls='sm', val='2026-12-31')], '입금자명, 고객, 청구번호') + list_info(1842, '이달 입금 <b>18,420,000</b> · 미분류 <b class="fc-red">7</b>건 · 마지막 계좌 수집 12-13 14:05') + table(['입금일시', '출처', '입금자명', '입금액', '청구 · 항목', '분류', '계산서 · 영수증', '메모', '관리'], rows, check=True) + list_btn(btn('팝빌 계좌 수집', 'btn-navy small') + btn('직접 입력', 'btn-white small', attrs='data-pop="#pop-match"') + btn('선택 계산서 일괄 발행', 'btn-white small', 'tax_form.html') + btn('엑셀', 'btn-white small'), '<span class="fs-xs fc-gray">계좌는 팝빌 계좌조회 API로 10분마다 자동 수집 · 카드는 PG 승인 콜백으로 즉시 등록</span>') + paging()
match = popup('pop-match', '입금 분류 · 홍길동 132,000원 (국민 · 12-13 09:12)', '<form data-demo>' + form_table([
    ('자동 제안', '<div class="notice-box info">B2026-0186 대한학원 호스팅 1G 132,000 과 금액 일치 (청구 미입금 154,000 중)</div>'),
    ('고객', '<div class="inline">' + inp('', '대한학원', 'md') + btn('검색', 'btn-white small') + '</div>', '청구', sel(['B2026-0186 호스팅+도메인 154,000 (미입금)', '청구 없이 직접 항목 지정'], 'lg')),
    ('입금 항목 <small class="fc-gray">동시 체크</small>', ITEM_TBL.format(rows=item_row(True, '호스팅', 'line', '이지워크 호스팅 1G · abc-academy.co.kr', '132,000', '132,000') + item_row(False, '도메인', 'line', 'abc-academy.co.kr 1년', '22,000', '0'), a='132,000', b='132,000', c='0') + '<span class="help">도메인 22,000은 미입금으로 남아 청구가 "부분 입금" 상태가 됩니다</span>'),
    ('입금자명 기록', '<div class="chk-group"><label><input type="checkbox" checked> "홍길동" 을 대한학원 입금자명으로 기억 (다음부터 자동매칭)</label></div>'),
    ('처리', '<div class="chk-group"><label><input type="checkbox" checked> 호스팅 기간 1년 연장</label><label><input type="checkbox" checked> 계산서 발행 (입금분 132,000)</label><label><input type="checkbox" checked> 고객 입금 확인 알림톡</label></div>'),
], col2=True) + '</form>', foot='<button type="button" class="btn-white" data-pop-close>닫기</button><button type="button" class="btn-main">분류 저장</button>', size='lg')
page('books_list.html', '입금 장부', 'tax', stats([('이달 입금', '18,420,000', '원', True), ('미분류', '7', '건'), ('미수금', '4,840,000', '원'), ('카드 결제', '12', '건')]) + box('입금 장부 (매출 원장)', inner, '계좌(팝빌 자동) · 카드(PG 자동) · 직접 입력 — 모든 입금이 여기 한 곳에 · 입금 줄에서 바로 계산서(영수) 발행 · 청구 시 발행(청구)한 건은 자동 연결'), extra_pop=match)
