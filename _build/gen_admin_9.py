# -*- coding: utf-8 -*-
"""관리자 9부 : 백업 현황판 · 입금 자동 대사 · 업종 프리셋"""
from gen_common import *

# ================= 1. 백업 현황판 (서버관리 > 백업) =================
def _bk(status):
    return {'ok': badge('정상', 'green'), 'warn': badge('지연', 'orange'), 'fail': badge('실패', 'red'), 'off': badge('미설정', 'gray')}[status]

rows = []
for d in [
    ('ok',   '한빛교육그룹', 'hanbit.co.kr', '디딤 2번', '12-24 03:02', '850MB', '디딤 + 외부(S3)', '7일 · 7개', '정상', ''),
    ('ok',   '케미코무역', 'chemiko.co.kr', '디딤 2번', '12-24 03:04', '320MB', '디딤 + 외부(S3)', '7일 · 7개', '정상', ''),
    ('warn', '새하늘병원', 'saehaneul.kr', '디딤 2번', '12-22 03:11', '2.1GB', '디딤만', '7일 · 5개', '2일 지연', '용량 초과로 외부 전송 실패 → 디딤 로컬만'),
    ('fail', '국립예술단체연합회', 'nafa.or.kr', '디딤 1번', '12-19 03:00', '-', '디딤만', '7일 · 0개', 'DB 접속 오류', 'mysqldump 권한 오류 (PHP 8.5 전환 후)'),
    ('ok',   '위매드', 'wemadenter.com', '카페24', '12-24 02:00', '410MB', '카페24 자동', '14일', '정상', '카페24 자체 백업 · ERP는 결과만 수집'),
    ('off',  '대한학원', 'abc-academy.co.kr', '디딤 2번', '-', '-', '-', '-', '미설정', '신규 세팅 · 백업 스케줄 등록 필요'),
    ('ok',   '빅하우스 (틈타다)', 'teumtada.com', '디딤 2번', '12-24 03:20', '3.4GB', '디딤 + 외부(S3)', '14일 · 14개', '정상', '상품 이미지 많음 · 주 1회 전체, 매일 증분'),
]:
    st, name, site, server, last, size, place, keep, res, note = d
    rows.append([_bk(st), (f'<a href="hosting_view.html" class="tit">{name}</a><span class="sub">{site}</span>', 'class="l"'), server, last, size, place, keep, (res, 'class="l"'), (note, 'class="l fs-xs fc-gray"'), btn('지금 백업', 'btn-white mini') + ' ' + btn('복원', 'btn-white mini')])

inner = search_bar([['상태 전체', '정상', '지연', '실패', '미설정'], ['서버 전체', '디딤 1번', '디딤 2번', '카페24'], ['저장처 전체', '디딤 + 외부', '디딤만', '카페24 자동']], '업체명, 사이트')
inner += list_info(312, '정상 298 · 지연 6 · 실패 3 · 미설정 5')
inner += table(['상태', '업체명 / 사이트', '서버', '최근 백업', '용량', '저장처', '보관', '결과', '메모', ''], rows, check=True)
inner += list_btn(btn('선택 지금 백업', 'btn-navy small') + btn('선택 스케줄 설정', 'btn-white small') + btn('실패 건 담당자 알림', 'btn-white small'), '<span class="fs-xs fc-gray">매일 03:00 DB + 주 1회 data 폴더 · 외부 저장은 S3 호환(네이버 오브젝트 스토리지) · 고객 마이페이지에 "최근 백업" 표시</span>')
body = stats([('관리 사이트', '312', '개'), ('오늘 정상', '298', '개', True), ('실패·지연', '9', '개'), ('외부 저장 미적용', '41', '개')])
body += box('백업 현황', inner)
body += box('백업 정책 (서버별)', table(['서버', '주기', '대상', '보관', '외부 저장', '최근 점검', ''], [
    [('디딤 2번', 'class="l"'), '매일 03:00 DB · 일 03:30 data', 'DB + data 폴더', '7일', badge('S3 호환', 'navy') + ' ncp-object', '12-24', btn('수정', 'btn-white mini')],
    [('디딤 1번', 'class="l"'), '매일 03:00 DB', 'DB만', '7일', badge('없음', 'red'), '12-19', btn('수정', 'btn-white mini')],
    [('카페24', 'class="l"'), '카페24 자동', '전체', '14일', badge('카페24', 'gray'), '-', btn('수정', 'btn-white mini')],
]) + '<p class="note">KT 장애 같은 서버 단위 사고 대비 — 디딤 로컬 백업만으로는 부족, 외부 저장이 기본</p><p class="note">복원은 담당자 확인 후 실행 · 복원 이력은 변경 이력에 기록</p>')
page('backup_list.html', '백업 현황', 'hosting', body)

# ================= 2. 입금 자동 대사 (장부 > 입금 대사) =================
def _conf(n):
    c = 'green' if n >= 90 else 'orange' if n >= 60 else 'red'
    return f'<b class="fc-{c}">{n}%</b>'

rows = []
for d in [
    ('12-24 09:12', '홍길동', '132,000', '국민', 'B2026-0186 대한학원 · 호스팅 1G', '132,000', 98, '금액 일치 + 입금자명 기억', 'ok'),
    ('12-24 09:40', '(주)케미코무역', '297,000', '국민', 'B2026-0190 케미코무역 · 호스팅+도메인+SSL', '297,000', 99, '금액·사업자명 일치', 'ok'),
    ('12-24 10:05', '새하늘병원', '352,000', '기업', 'B2026-0188 새하늘병원 · 호스팅 3G+도메인', '352,000', 97, '금액·업체명 일치', 'ok'),
    ('12-24 10:30', '박지영', '3,520,000', '국민', 'B2026-0171 한빛교육그룹 · 잔금', '3,872,000', 55, '금액 불일치 (-352,000) · 담당자명 일치', 'chk'),
    ('12-24 11:02', '김철수', '165,000', '국민', '후보 2건 · 금액 일치', '165,000', 40, '같은 금액 청구 2건 (위매드 / 이엠석재)', 'chk'),
    ('12-24 11:45', '이지워크디자인', '-330,000', '국민', '-', '-', 0, '출금 · 자사 이체 → 대사 제외', 'skip'),
    ('12-24 13:10', 'NAVERPAY', '88,000', '기업', '-', '-', 0, '청구 없음 · PG 정산 추정', 'skip'),
]:
    t, who, amt, bank, bill, bamt, conf, why, st = d
    act = btn('확정', 'btn-navy mini') if st == 'ok' else btn('직접 분류', 'btn-white mini', attrs='data-pop="#pop-match2"') if st == 'chk' else btn('제외', 'btn-white mini')
    rows.append({'attrs': '' if st != 'chk' else 'class="hl"', 'cells': [t, (who, 'class="l"'), (amt, 'class="r fw-b"'), bank, (bill, 'class="l"'), (bamt, 'class="r"'), _conf(conf), (why, 'class="l fs-xs fc-gray"'), act]})

inner = search_bar([['계좌 전체', '국민은행', '기업은행'], ['결과 전체', '자동매칭', '확인 필요', '제외'], '<div class="inline">' + inp(typ='date', cls='sm') + '<span>~</span>' + inp(typ='date', cls='sm') + '</div>'], '입금자명, 금액')
inner += list_info(7, '오늘 수집 7건 · 자동매칭 3 · 확인 필요 2 · 제외 2')
inner += table(['입금 일시', '입금자명', '입금액', '계좌', '매칭 청구', '청구액', '신뢰도', '판단 근거', ''], rows, check=True)
inner += list_btn(btn('신뢰도 90% 이상 일괄 확정', 'btn-main small') + btn('선택 확정', 'btn-navy small'), '<span class="fs-xs fc-gray">확정 시 청구 입금 처리 · 기간 연장 · 계산서 발행 · 고객 입금 확인 알림톡이 한 번에 실행</span>')
rule = box('대사 규칙', form_table([
    ('수집', '<div class="chk-group"><label><input type="checkbox" checked> 팝빌 계좌조회 · 10분마다</label><label><input type="checkbox" checked> PG 정산 (나이스페이)</label></div>'),
    ('자동 확정', '<div class="inline">신뢰도 ' + inp('', '95', 'xs') + '<span>% 이상은 사람 확인 없이 확정 · 그 미만은 "확인 필요"로 남김</span></div>'),
    ('매칭 순서', '① 금액 + 입금자명 기억 → ② 금액 + 사업자/업체명 → ③ 금액 + 담당자명 → ④ 금액만 (후보 1건일 때)'),
    ('금액 차이', '<div class="chk-group"><label><input type="checkbox" checked> ±1,000원 이내는 일치로 (수수료)</label><label><input type="checkbox"> 부분 입금 허용 (잔액 미수 처리)</label></div>'),
    ('제외', '<div class="chk-group"><label><input type="checkbox" checked> 자사 계좌 간 이체</label><label><input type="checkbox" checked> 출금</label><label><input type="checkbox" checked> 청구 없는 PG 정산은 매출 현황으로</label></div>'),
    ('알림', '<div class="chk-group"><label><input type="checkbox" checked> 확인 필요 건 발생 시 담당자 알림</label><label><input type="checkbox" checked> 입금 확정 시 고객에게 알림톡</label></div>'),
]))
match2 = popup('pop-match2', '직접 분류 · 박지영 3,520,000원 (국민 · 12-24 10:30)', '<form data-demo>' + form_table([
    ('자동 제안', '<div class="notice-box">B2026-0171 한빛교육그룹 잔금 3,872,000 과 352,000 차이 — 호스팅 3G+도메인(352,000)을 별도 입금한 이력이 있어 잔금만 먼저 입금한 것으로 추정</div>'),
    ('청구', sel(['B2026-0171 한빛교육그룹 잔금 3,872,000 (미입금)', '청구 없이 직접 항목 지정'], 'lg')),
    ('처리', '<div class="chk-group"><label><input type="radio" name="m2" checked> 부분 입금 — 잔액 352,000 미수로 남김</label><label><input type="radio" name="m2"> 전액 입금으로 처리 (차액 할인)</label><label><input type="radio" name="m2"> 다른 청구와 합산</label></div>'),
    ('입금자명 기록', '<div class="chk-group"><label><input type="checkbox" checked> "박지영" 을 한빛교육그룹 입금자명으로 기억</label></div>'),
]) + '</form>', foot='<button type="button" class="btn-white" data-pop-close>닫기</button><button type="button" class="btn-main">분류 저장</button>', size='lg')
body = stats([('이달 입금', '42', '건'), ('자동 확정', '35', '건', True), ('확인 필요', '7', '건'), ('자동화율', '83', '%')])
body += box('입금 대사 (자동 매칭)', inner) + rule
page('deposit_match.html', '입금 대사', 'tax', body, extra_pop=match2)

# ================= 7. 업종 프리셋 (시스템설정 > 업종 프리셋) =================
PRESETS = [
    ('webagency', '웹에이전시', True, '프로젝트 · 호스팅 · 유지보수 · 견적/제안', '프로젝트 / 견적문의 / AS 요청 / 호스팅', '계약 → 기획 → 디자인 → 퍼블리싱 → 개발 → 검수 → 완료', '홈페이지 리뉴얼 · 쇼핑몰 · 유지보수', '웹에이전시 IT 소식'),
    ('academy', '학원', False, '수강생 · 반 · 수강료 · 상담', '수강생 / 상담 / 수강 등록 / 반 편성', '상담 → 레벨테스트 → 등록 → 수강 → 종강', '수강 안내 · 수강료 청구 · 결석 안내', '교육 업계 IT 소식'),
    ('clinic', '병원·의원', False, '환자 · 예약 · 비급여 · 상담', '환자 / 예약 / 상담 / 비급여 청구', '예약 → 내원 → 진료 → 수납 → 재진', '예약 안내 · 검사 결과 · 재진 안내', '병원 IT 소식'),
    ('factory', '제조·납품', False, '거래처 · 발주 · 납품 · 수금', '거래처 / 발주 / 납품 / 수금', '견적 → 발주 → 생산 → 납품 → 수금', '납품 안내 · 거래명세서 · 수금 안내', '제조업 IT 소식'),
    ('law', '법률·세무', False, '의뢰인 · 사건 · 수임 · 기일', '의뢰인 / 사건 / 상담 / 수임료', '상담 → 수임 → 진행 → 종결', '기일 안내 · 서류 요청 · 수임료 청구', '전문직 IT 소식'),
]
cards = '<div class="type-pick">'
for code, name, on, desc, menu, step, tpl, news in PRESETS:
    cards += f'<label class="pick{" on" if on else ""}"><input type="radio" name="preset" value="{code}"{" checked" if on else ""}><b>{name}</b><small>{desc}</small></label>'
cards += '</div>'
tbl = table(['업종', '메뉴명 (프로젝트 → ?)', '진행단계', '기본 템플릿', '마이페이지 소식'], [[(badge(n, 'navy' if on else 'gray') + ' ' + n, 'class="l"'), (m, 'class="l"'), (s, 'class="l"'), (t, 'class="l"'), (w, 'class="l"')] for c, n, on, d, m, s, t, w in PRESETS])
body = box('업종 선택', cards + '<p class="note">프리셋은 "용어 · 메뉴명 · 진행단계 · 템플릿 · 마이페이지 소식 분류"를 한 번에 바꾸는 묶음 — 데이터 구조는 같음</p><p class="note">바꿔도 기존 데이터는 그대로 · 용어만 다시 그려짐 (ERP 나라 데모에서 업종 눌러 보는 용도)</p>', nopad=False)
body += box('프리셋별 적용 내용', tbl)
body += box('용어 사전 (현재 프리셋 · 직접 수정 가능)', form_table([
    ('프로젝트', '<div class="inline">' + inp('', '프로젝트', 'sm') + '<span class="fc-gray fs-xs">학원: 수강생 · 병원: 환자 · 제조: 거래처</span></div>', '고객', inp('', '고객', 'sm')),
    ('견적문의', inp('', '견적문의', 'sm'), '요청 (AS·수정)', inp('', '요청', 'sm')),
    ('계약금액', inp('', '계약금액', 'sm'), '담당', inp('', '담당', 'sm')),
    ('마이페이지', inp('', '마이페이지', 'sm'), '소식 분류', inp('', '웹에이전시 IT 소식', 'md')),
], col2=True) + list_btn(btn('프리셋 기본값으로 되돌리기', 'btn-white small'), ''))
page('config_industry.html', '업종 프리셋', 'config', body, h2='업종 프리셋')
