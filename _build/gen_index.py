# -*- coding: utf-8 -*-
"""루트 index.html — 전체 화면 목록 (사이트맵)"""
from gen_common import *
GNB_ALL = GNB + GNB2 + GNB3

groups = [
    ('공통', [('로그인', 'login.html'), ('대시보드', 'index.html')]),
]
for key, name, href in GNB_ALL:
    groups.append((name, [i for g, items in SITE_MENU for i in items] if key == 'site' else SUBTABS[key]))
groups.append(('사내 게시판', [('게시판 목록', 'board_list.html'), ('게시글 보기', 'board_view.html'), ('글쓰기', 'board_form.html')]))
groups.append(('나의 업무 (개인)', SUBTABS['my'] + [('내 정보', 'my_info.html'), ('출퇴근·연차', 'my_commute.html')]))
for grp, items in CONFIG_MENU:
    groups.append(('설정 · ' + grp, items + ([('사업자 등록', 'config_company_form.html'), ('직원 등록', 'config_staff_form.html')] if grp == '기본' else [])))

client = [('로그인', 'login.html'), ('홈', 'index.html'), ('내 프로젝트', 'project_list.html'), ('프로젝트 상세 (시안 승인)', 'project_view.html'), ('요청사항', 'request_list.html'), ('요청 등록', 'request_form.html'), ('요청 상세', 'request_view.html'), ('서비스·만료 (기간 연장)', 'service_list.html'), ('결제·계산서', 'payment_list.html'), ('알림·공지', 'notice_list.html'), ('공지 보기', 'notice_view.html'), ('내 정보', 'profile.html'), ('이용안내', 'guide.html')]

html = '''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>이지워크 ERP 프론트 — 화면 목록</title>
<link rel="stylesheet" href="assets/css/reset.css">
<style>
body{background:var(--light);padding:40px 16px;}
.wrap{max-width:1100px;margin:0 auto;}
h1{font-size:26px;margin-bottom:6px;}
h1 small{font-size:13px;color:var(--gray);font-weight:400;margin-left:10px;}
.desc{color:var(--dark);font-size:13px;margin-bottom:24px;line-height:1.7;}
h2{font-size:17px;margin:30px 0 10px;padding-left:10px;border-left:4px solid var(--navy);}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;}
.grp{background:#fff;border:1px solid var(--line);}
.grp h3{font-size:13px;padding:10px 14px;background:var(--navy);color:#fff;}
.grp li a{display:flex;justify-content:space-between;gap:8px;padding:8px 14px;border-bottom:1px solid var(--line-light);font-size:13px;}
.grp li a code{font-size:11px;color:var(--gray);}
.tree{background:#fff;border:1px solid var(--line);padding:16px;font:12px/1.7 Consolas,monospace;white-space:pre;overflow:auto;}
@media (max-width:999px){.grid{grid-template-columns:1fr;}}
</style>
</head>
<body>
<div class="wrap">
<h1>EasyWork ERP 프론트<small>v0.1 · 정적 HTML/CSS/JS · 2026-12-13</small></h1>
<p class="desc">관리자 63개 + 고객 마이페이지 13개 화면. 외부 라이브러리 없음 (Pretendard 폰트 · Font Awesome 아이콘 CDN만 사용).<br>
좌·우 개인 패널은 상단 아이콘으로 켜고 끄며, 프로필 메뉴 &gt; 패널·위젯 설정에서 위젯을 선택합니다 (브라우저 localStorage에 저장 — 서버 연동 시 직원별 설정 테이블로 교체).</p>

<h2>관리자 (admin/)</h2>
<div class="grid">
'''
for name, items in groups:
    html += f'<div class="grp"><h3>{name}</h3><ul>'
    seen = set()
    for n, h in items:
        f = h.split('?')[0]
        if f in seen:
            continue
        seen.add(f)
        html += f'<li><a href="admin/{h}">{n}<code>{f}</code></a></li>'
    html += '</ul></div>\n'
html += '</div>\n<h2>고객 마이페이지 (client/)</h2>\n<div class="grid">\n<div class="grp"><h3>고객센터 (웹앱형 · 모바일 우선)</h3><ul>'
for n, h in client:
    html += f'<li><a href="client/{h}">{n}<code>{h}</code></a></li>'
html += '''</ul></div>
<div class="grp"><h3>제안서 열람 (proposal/)</h3><ul><li><a href="proposal/index.html">타겟 업체가 링크로 보는 HTML 제안서 (열람 기록·PDF·문의)<code>proposal/index.html</code></a></li><li><a href="proposal/estimate.html">고객이 링크로 보는 서비스 견적서 (카드결제·PDF·사업자등록증·통장사본)<code>proposal/estimate.html</code></a></li></ul></div>
<div class="grp"><h3>전자서명 (sign/)</h3><ul><li><a href="sign/index.html">근로계약서 서명 페이지 (직원·고객 공용 엔진)<code>sign/index.html</code></a></li></ul></div>
</div>
<h2>폴더 구조</h2>
<div class="tree">easywork-front/
├─ index.html                 이 화면 목록
├─ assets/
│   ├─ css/reset.css          리셋 + :root 변수 (색·간격·글자·z-index)
│   ├─ css/common.css         폼요소·버튼·배지·탭 (어디서나)
│   ├─ css/layout.css         #header / #container(#lpanel·#content·#rpanel) / #footer
│   ├─ css/module.css         search·list·form·view·pop·widget·comment + 전용
│   ├─ css/client.css         고객 마이페이지 레이아웃 + UI
│   ├─ js/ui.js               탭·팝업·드롭다운·전체선택·패널 개인화·메모 (바닐라 JS)
│   └─ img/user.svg
├─ admin/                     관리자 화면 (63)
├─ client/                    고객 마이페이지 (13)
├─ proposal/                  제안서 열람 페이지 (DB → HTML, 열람 기록, PDF)
├─ sign/                      전자서명 페이지 (근로·프로젝트·유지보수 계약 공용)
└─ _build/                    생성 스크립트 (python3 gen_admin_1.py … gen_client.py) — 수정 후 재생성용
</div>
</div>
</body>
</html>
'''
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(html)
print('  index.html')
