# EasyWork ERP — 프론트 (정적 HTML)

(주)이그리프 이지워크 ERP 관리자 + 고객 마이페이지 프론트엔드. 외부 라이브러리 없음 (Pretendard 폰트, Font Awesome 아이콘 CDN만 사용).

- `index.html` — 전체 화면 목록
- `assets/css/reset.css` — 리셋 + :root 변수
- `assets/css/admin.css` — 관리자 레이아웃 + UI
- `assets/css/client.css` — 고객 마이페이지
- `assets/js/ui.js` — 탭·팝업·드롭다운·패널 개인화 (바닐라 JS)
- `admin/` — 관리자 화면
- `client/` — 고객 마이페이지
- `_build/` — 화면 생성 스크립트 (`python3 gen_admin_1.py` … `gen_client.py` `gen_index.py`)

## 서버에 올리기
Code → Download ZIP → 압축 풀어 FTP 업로드. `_build/`는 올리지 않아도 됩니다.
