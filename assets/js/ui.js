/* ============================================================
   ui.js — 공통 UI (라이브러리 없음)
   탭 / 레이어팝업 / 드롭다운 / 전체선택 / 패널 개인화 / 모바일 메뉴
   ============================================================ */
(function(){
	var $  = function(s, c){ return (c||document).querySelector(s); };
	var $$ = function(s, c){ return Array.prototype.slice.call((c||document).querySelectorAll(s)); };

	/* ---------- 저장소 (개인 설정 : localStorage) ---------- */
	var store = {
		get: function(k, d){ try{ var v = localStorage.getItem('ew_'+k); return v === null ? d : JSON.parse(v); }catch(e){ return d; } },
		set: function(k, v){ try{ localStorage.setItem('ew_'+k, JSON.stringify(v)); }catch(e){} }
	};

	/* ---------- 탭 : .tab > li > a[data-tab="#id"] ---------- */
	document.addEventListener('click', function(e){
		var a = e.target.closest('[data-tab]');
		if(!a) return;
		e.preventDefault();
		var group = a.closest('.tab');
		$$('li', group).forEach(function(li){ li.classList.remove('on'); });
		a.parentNode.classList.add('on');
		var wrap = group.parentNode;
		$$('.tab-con', wrap).forEach(function(c){ c.classList.remove('on'); });
		var target = $(a.getAttribute('data-tab'));
		if(target) target.classList.add('on');
	});

	/* ---------- 레이어 팝업 : [data-pop="#id"] / .pop-close / .pop-bg ---------- */
	function openPop(id){
		var p = $(id); if(!p) return;
		p.classList.add('on'); document.body.classList.add('pop-open');
	}
	function closePop(p){
		p.classList.remove('on');
		if(!$('.pop.on')) document.body.classList.remove('pop-open');
	}
	document.addEventListener('click', function(e){
		var o = e.target.closest('[data-pop]');
		if(o){ e.preventDefault(); openPop(o.getAttribute('data-pop')); return; }
		var c = e.target.closest('.pop-close, .pop-bg, [data-pop-close]');
		if(c){ e.preventDefault(); closePop(c.closest('.pop')); }
	});
	document.addEventListener('keydown', function(e){
		if(e.key === 'Escape') $$('.pop.on').forEach(closePop);
	});

	/* ---------- 드롭다운 : #header .util > li > button ---------- */
	document.addEventListener('click', function(e){
		var btn = e.target.closest('[data-dropdown]');
		var openLi = $$('#header .util > li.open');
		if(btn){
			e.preventDefault();
			var li = btn.parentNode;
			openLi.forEach(function(x){ if(x !== li) x.classList.remove('open'); });
			li.classList.toggle('open');
		}else if(!e.target.closest('#header .util .dropdown')){
			openLi.forEach(function(x){ x.classList.remove('open'); });
		}
	});

	/* ---------- 통합검색 : #header .gsearch (데모 — 2글자 이상이면 결과 패널) ---------- */
	var gs = document.querySelector('#header .gsearch'), gsIn = document.getElementById('gsearch');
	if(gs && gsIn){
		var gsItems = function(){ return $$('#header .gsearch .gs-grp li'); };
		var gsIdx = -1;
		var gsShow = function(on){ gs.classList.toggle('on', on); if(!on){ gsIdx = -1; gsItems().forEach(function(x){ x.classList.remove('on'); }); } };
		gsIn.addEventListener('input', function(){ gsShow(gsIn.value.trim().length >= 2); });
		gsIn.addEventListener('focus', function(){ if(gsIn.value.trim().length >= 2) gsShow(true); });
		gsIn.addEventListener('keydown', function(e){
			var items = gsItems();
			if(e.key === 'ArrowDown' || e.key === 'ArrowUp'){
				e.preventDefault(); if(!gs.classList.contains('on')) return;
				gsIdx = (gsIdx + (e.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length;
				items.forEach(function(x, i){ x.classList.toggle('on', i === gsIdx); });
				if(items[gsIdx]) items[gsIdx].scrollIntoView({block:'nearest'});
			}else if(e.key === 'Enter'){
				if(gsIdx >= 0 && items[gsIdx]){ e.preventDefault(); location.href = items[gsIdx].querySelector('a').getAttribute('href'); }
			}else if(e.key === 'Escape'){ gsShow(false); gsIn.blur(); }
		});
		var gsOpen = function(on){ gs.classList.toggle('open', on); if(on){ gsIn.focus(); gsIn.select(); }else{ gsShow(false); } };
		gs.querySelector('.gs-btn').addEventListener('click', function(){ gsOpen(!gs.classList.contains('open')); });
		document.addEventListener('keydown', function(e){
			if(e.key === '/' && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)){ e.preventDefault(); gsOpen(true); }
			if(e.key === 'Escape' && gs.classList.contains('open')) gsOpen(false);
		});
		document.addEventListener('click', function(e){ if(!e.target.closest('#header .gsearch')) gsOpen(false); });
	}

	/* ---------- 전체선택 : input[data-chk-all="name"] ---------- */
	document.addEventListener('change', function(e){
		var all = e.target.closest('[data-chk-all]');
		if(!all) return;
		var name = all.getAttribute('data-chk-all');
		$$('input[name="'+name+'"]').forEach(function(c){ c.checked = all.checked; });
	});

	/* ---------- 모바일 메뉴 ---------- */
	document.addEventListener('click', function(e){
		var t = e.target.closest('.m-toggle');
		if(!t) return;
		$('#header').classList.toggle('menu-open');
	});

	/* ---------- 패널 개인화 ---------- */
	var WIDGETS = {
		lpanel: [
			{ id:'my-project',     name:'나의 프로젝트' },
			{ id:'my-maintenance', name:'나의 유지보수' },
			{ id:'my-work',        name:'나의 업무' }
		],
		rpanel: [
			{ id:'favorite', name:'즐겨찾기' },
			{ id:'memo',     name:'메모' },
			{ id:'schedule', name:'일정' }
		]
	};
	function applyPanels(){
		var cfg = store.get('panel', { lpanel:true, rpanel:true, widgets:{} });
		document.body.classList.toggle('rpanel-off', cfg.rpanel === false);
		$$('.widget[data-widget]').forEach(function(w){
			var id = w.getAttribute('data-widget');
			var on = cfg.widgets[id];
			w.style.display = (on === false) ? 'none' : '';
		});
		$$('[data-panel-toggle]').forEach(function(b){
			var k = b.getAttribute('data-panel-toggle');
			b.classList.toggle('on', !!cfg[k]);
		});
	}
	document.addEventListener('click', function(e){
		var b = e.target.closest('[data-panel-toggle]');
		if(!b) return;
		e.preventDefault();
		var cfg = store.get('panel', { lpanel:true, rpanel:true, widgets:{} });
		var k = b.getAttribute('data-panel-toggle');
		cfg[k] = !cfg[k];
		store.set('panel', cfg); applyPanels();
	});
	/* 위젯 설정 팝업 : 체크 즉시 반영 */
	document.addEventListener('change', function(e){
		if(!e.target.closest('#pop-widget')) return;
		var cfg = store.get('panel', { lpanel:true, rpanel:true, widgets:{} });
		$$('#pop-widget input[data-widget-id]').forEach(function(c){
			cfg.widgets[c.getAttribute('data-widget-id')] = c.checked;
		});
		var rp = $('#pop-widget input[name=use_rpanel]'); if(rp) cfg.rpanel = rp.checked;
		store.set('panel', cfg); applyPanels();
	});
	function fillWidgetPop(){
		var pop = $('#pop-widget'); if(!pop) return;
		var cfg = store.get('panel', { lpanel:true, rpanel:true, widgets:{} });
		$$('#pop-widget input[data-widget-id]').forEach(function(c){
			var on = cfg.widgets[c.getAttribute('data-widget-id')];
			c.checked = (on !== false);
		});
		var rp = $('#pop-widget input[name=use_rpanel]'); if(rp) rp.checked = (cfg.rpanel !== false);
	}
	document.addEventListener('click', function(e){
		if(e.target.closest('[data-pop="#pop-widget"]')) fillWidgetPop();
	});



	/* ---------- 즐겨찾기 위젯 + 편집 팝업 (데모 : localStorage) ---------- */
	var FAV_DEFAULT = [
		{ n:'프로젝트 등록', u:'project_form.html', i:'ti-folder-plus' },
		{ n:'계산서 발행',   u:'tax_form.html',     i:'ti-file-invoice' },
		{ n:'호스팅 만료',   u:'hosting_list.html', i:'ti-server' },
		{ n:'입금 장부',     u:'books_list.html',   i:'ti-currency-won' }
	];
	var FAV_MENU = [
		['프로젝트 목록','project_list.html'],['프로젝트 등록','project_form.html'],['견적문의','inquiry_list.html'],['견적서 작성','estimate_form.html'],
		['타겟 업체','proposal_list.html'],['제안서','proposal_doc_list.html'],['건별 요청','as_list.html'],['정액 계약','maintenance_list.html'],
		['호스팅','hosting_list.html'],['도메인','domain_list.html'],['견적·명세서','service_estimate_list.html'],['회원 목록','customer_list.html'],
		['안내 발송','notice_send.html'],['결재','approval_list.html'],['지원사업','business_list.html'],['협력사','partner_list.html'],
		['세금계산서','tax_list.html'],['계산서 발행','tax_form.html'],['입금 장부','books_list.html'],['매출','sales_list.html'],['직원 관리','config_staff.html']
	];
	function getFav(){ return store.get('fav', FAV_DEFAULT); }
	function renderFav(){
		var box = $('#fav-list'); if(!box) return;
		box.innerHTML = getFav().map(function(f){
			var ic = (f.i || 'ti-star'); return '<a href="' + f.u + '"><svg class="ti ' + ic + '"><use href="../assets/icons/sprite.svg#' + ic.replace(/^ti-/, '') + '"/></svg>' + f.n + '</a>';
		}).join('') || '<span class="fs-xs fc-gray" style="grid-column:span 2;padding:6px">편집에서 추가하세요</span>';
	}
	function favRow(f){
		return '<tr draggable="true"><td class="drag"><svg class="ti ti-grip-vertical fc-gray"><use href="../assets/icons/sprite.svg#grip-vertical"/></svg></td>' +
			'<td><input type="text" value="' + (f.i || 'ti-star') + '" class="fav-i" style="width:100%"></td>' +
			'<td><input type="text" value="' + f.n + '" class="fav-n" style="width:100%"></td>' +
			'<td><input type="text" value="' + f.u + '" class="fav-u" style="width:100%"></td>' +
			'<td><button type="button" class="btn-red-line mini" data-fav-del>삭제</button></td></tr>';
	}
	function fillFavPop(){
		var tb = $('#fav-edit tbody'); if(!tb) return;
		tb.innerHTML = getFav().map(favRow).join('');
		var selm = $('#fav-menu');
		if(selm && selm.options.length <= 1) FAV_MENU.forEach(function(m){ var o = document.createElement('option'); o.value = m[1]; o.textContent = m[0]; selm.appendChild(o); });
	}
	function readFavPop(){
		return $$('#fav-edit tbody tr').map(function(tr){
			return { n: tr.querySelector('.fav-n').value.trim() || '이름 없음', u: tr.querySelector('.fav-u').value.trim() || '#', i: tr.querySelector('.fav-i').value.trim() || 'ti-star' };
		}).slice(0, 12);
	}
	document.addEventListener('click', function(e){
		if(e.target.closest('[data-pop="#pop-fav"]')) fillFavPop();
		var tb = $('#fav-edit tbody');
		if(e.target.closest('[data-fav-add-menu]')){
			var selm = $('#fav-menu'); if(!selm.value) return;
			tb.insertAdjacentHTML('beforeend', favRow({ n: selm.options[selm.selectedIndex].text, u: selm.value, i: 'ti-star' })); selm.value = '';
		}
		if(e.target.closest('[data-fav-add-current]')){
			var h2 = $('.page-head h2'); var name = h2 ? h2.childNodes[0].textContent.trim() : document.title;
			tb.insertAdjacentHTML('beforeend', favRow({ n: name, u: location.pathname.split('/').pop() || 'index.html', i: 'ti-star' }));
		}
		if(e.target.closest('[data-fav-del]')){ e.target.closest('tr').remove(); }
		if(e.target.closest('[data-fav-save]')){ store.set('fav', readFavPop()); renderFav(); closePop($('#pop-fav')); }
	});
	/* 즐겨찾기 행 드래그 순서 */
	var dragRow = null;
	document.addEventListener('dragstart', function(e){ var tr = e.target.closest && e.target.closest('#fav-edit tbody tr'); if(tr){ dragRow = tr; e.dataTransfer.effectAllowed = 'move'; } });
	document.addEventListener('dragover', function(e){ if(!dragRow) return; var tr = e.target.closest('#fav-edit tbody tr'); if(!tr || tr === dragRow) return; e.preventDefault(); var r = tr.getBoundingClientRect(); tr.parentNode.insertBefore(dragRow, e.clientY < r.top + r.height / 2 ? tr : tr.nextSibling); });
	document.addEventListener('dragend', function(){ dragRow = null; });
	renderFav();

	/* ---------- 코멘트 박스 : 드래그·붙여넣기 첨부, 바이트 수, 발송 버튼 (데모) ---------- */
	function fmtSize(b){ return b > 1048576 ? (b / 1048576).toFixed(1) + 'MB' : Math.max(1, Math.round(b / 1024)) + 'KB'; }
	function cmtNow(){ var d = new Date(), z = function(n){ return (n < 10 ? '0' : '') + n; }; return z(d.getMonth() + 1) + '-' + z(d.getDate()) + ' ' + z(d.getHours()) + ':' + z(d.getMinutes()); }
	function cmtAttachHtml(items){
		var imgs = items.filter(function(i){ return i.img; }), files = items.filter(function(i){ return !i.img; }), h = '';
		if(imgs.length) h += '<div class="cmt-imgs">' + imgs.map(function(i){ return '<a href="' + i.url + '" data-lightbox title="' + i.name + '"><img src="' + i.url + '" alt=""></a>'; }).join('') + '</div>';
		if(files.length) h += '<ul class="cmt-files">' + files.map(function(i){ return '<li><svg class="ti ti-file"><use href="../assets/icons/sprite.svg#file"/></svg><a href="' + i.url + '" download="' + i.name + '">' + i.name + '</a><small>' + i.size + ' · ' + cmtNow() + '</small></li>'; }).join('') + '</ul>';
		return h;
	}
	/* 이미지 확대 (lightbox) */
	document.addEventListener('click', function(e){
		var a = e.target.closest('[data-lightbox]');
		if(a){ e.preventDefault(); var lb = document.createElement('div'); lb.className = 'lightbox'; lb.innerHTML = '<img src="' + a.getAttribute('href') + '" alt=""><span>' + (a.getAttribute('title') || '') + ' · 클릭하면 닫힘</span>'; document.body.appendChild(lb); return; }
		var lb2 = e.target.closest('.lightbox'); if(lb2) lb2.remove();
	});
	document.addEventListener('keydown', function(e){ if(e.key === 'Escape') $$('.lightbox').forEach(function(x){ x.remove(); }); });
	function cmtAddFiles(box, files){
		var ul = box.querySelector('[data-comment-files]');
		Array.prototype.forEach.call(files, function(f){
			var li = document.createElement('li');
			var url = URL.createObjectURL(f); li.setAttribute('data-url', url); li.setAttribute('data-size', fmtSize(f.size)); li.setAttribute('data-img', /^image\//.test(f.type) ? '1' : '');
			if(/^image\//.test(f.type)){ var img = document.createElement('img'); img.src = url; li.appendChild(img); }
			li.insertAdjacentHTML('beforeend', '<b>' + f.name + '</b><small class="fc-gray">' + fmtSize(f.size) + '</small><button type="button" title="제거">×</button>');
			ul.appendChild(li);
		});
	}
	$$('[data-comment-box]').forEach(function(box){
		var drop = box.querySelector('[data-comment-drop]'), ta = box.querySelector('textarea'), cnt = box.querySelector('[data-comment-count]');
		['dragenter','dragover'].forEach(function(ev){ drop.addEventListener(ev, function(e){ e.preventDefault(); drop.classList.add('over'); }); });
		['dragleave','drop'].forEach(function(ev){ drop.addEventListener(ev, function(e){ e.preventDefault(); drop.classList.remove('over'); }); });
		drop.addEventListener('drop', function(e){ if(e.dataTransfer && e.dataTransfer.files.length) cmtAddFiles(box, e.dataTransfer.files); });
		ta.addEventListener('paste', function(e){ var fs = []; Array.prototype.forEach.call(e.clipboardData.items, function(it){ if(it.kind === 'file') fs.push(it.getAsFile()); }); if(fs.length){ e.preventDefault(); cmtAddFiles(box, fs); } });
		ta.addEventListener('input', function(){ var b = new Blob([ta.value]).size; cnt.textContent = b + ' 바이트' + (b > 90 ? ' · LMS 발송' : ' · SMS 90바이트 초과 시 LMS'); });
		box.querySelector('[data-comment-input]').addEventListener('change', function(){ cmtAddFiles(box, this.files); this.value = ''; });
		box.addEventListener('click', function(e){
			if(e.target.closest('.comment-files button')){ e.target.closest('li').remove(); return; }
			var b = e.target.closest('[data-comment-send]'); if(!b) return;
			if(!ta.value.trim()){ ta.focus(); return; }
			var kind = b.getAttribute('data-comment-send'), label = {mail:'코멘트 등록 · 이메일 발송', talk:'코멘트 등록 · 알림톡 발송', sms:'코멘트 등록 · SMS 발송', open:'코멘트 등록 (고객 공개)', private:'비공개 코멘트 등록'}[kind];
			var list = box.parentNode.querySelector('.comment-list');
			if(list){
				var li = document.createElement('li'); if(kind === 'private') li.className = 'private';
				var files = cmtAttachHtml($$('.comment-files li', box).map(function(x){ return {name: x.querySelector('b').textContent, url: x.getAttribute('data-url'), size: x.getAttribute('data-size'), img: x.getAttribute('data-img') === '1'}; }));
				li.innerHTML = '<span class="who">나<small>' + (kind === 'private' ? '비공개' : '공개') + (kind === 'mail' ? ' · 이메일' : kind === 'talk' ? ' · 알림톡' : kind === 'sms' ? ' · SMS' : '') + '</small></span><span>' + ta.value.replace(/</g, '&lt;').replace(/\n/g, '<br>') + files + '</span><span class="date">방금</span>';
				list.insertBefore(li, list.firstElementChild);
			}
			ta.value = ''; box.querySelector('[data-comment-files]').innerHTML = ''; cnt.textContent = '0 바이트'; showToast(label + ' (데모)');
		});
	});

	/* ---------- 저장 토스트 + 설정 즉시 저장 (데모) ---------- */
	function showToast(msg){
		var t = document.querySelector('.saved-toast'); if(!t){ t = document.createElement('div'); t.className = 'saved-toast'; document.body.appendChild(t); }
		t.textContent = msg; t.classList.add('on'); clearTimeout(t._tm); t._tm = setTimeout(function(){ t.classList.remove('on'); }, 1600);
	}
	document.addEventListener('change', function(e){
		if(e.target.closest('form[data-autosave]')) showToast('저장됨 ✓');
	});

	/* ---------- 등록 폼 "더 입력" : .form-tab (필수 탭만 먼저) ---------- */
	$$('.form-tab').forEach(function(w){
		var lis = $$('.tab > li', w).slice(1); lis.forEach(function(li){ li.classList.add('more-hidden'); });
		var btn = document.createElement('button'); btn.type = 'button'; btn.className = 'btn-white small tab-more-btn'; btn.innerHTML = '더 입력 ▼ <small class="fc-gray">(일정·금액·호스팅·도메인 …)</small>';
		w.insertBefore(btn, w.firstChild);
		btn.addEventListener('click', function(){ var hidden = lis[0].classList.contains('more-hidden'); lis.forEach(function(li){ li.classList.toggle('more-hidden', !hidden); }); btn.innerHTML = hidden ? '접기 ▲' : '더 입력 ▼ <small class="fc-gray">(일정·금액·호스팅·도메인 …)</small>'; });
	});

	/* ---------- 비고 인라인 수정 (.memo-edit) ---------- */
	document.addEventListener('click', function(e){
		var m = e.target.closest('.memo-edit'); if(!m || m.isContentEditable) return;
		e.stopPropagation(); m.contentEditable = 'true'; m.classList.add('on'); if(m.querySelector('i')) m.textContent = ''; m.focus();
	});
	document.addEventListener('focusout', function(e){
		var m = e.target.closest && e.target.closest('.memo-edit'); if(!m) return;
		m.contentEditable = 'false'; m.classList.remove('on'); if(!m.textContent.trim()) m.innerHTML = '<i class="fc-gray">-</i>';
	});
	document.addEventListener('keydown', function(e){ if(e.key === 'Enter' && e.target.closest && e.target.closest('.memo-edit')){ e.preventDefault(); e.target.blur(); } });

	/* ---------- 버튼 토글 (.btn-toggle button.on) ---------- */
	document.addEventListener('click', function(e){
		var b = e.target.closest('.btn-toggle button'); if(!b) return;
		e.preventDefault(); $$('.btn-toggle button', b.parentNode).forEach(function(x){ x.classList.toggle('on', x === b); });
	});

	/* ---------- 목록 단계 배지 클릭 → 값 선택 레이어 (.badge.pick[data-pick="이름:색|…"]) ---------- */
	var pickMenu = null, pickTarget = null;
	function closePick(){ if(pickMenu){ pickMenu.remove(); pickMenu = null; pickTarget = null; } }
	document.addEventListener('click', function(e){
		var b = e.target.closest('.badge.pick');
		if(!b){ if(!e.target.closest('.pick-menu')) closePick(); return; }
		e.preventDefault(); e.stopPropagation();
		if(pickTarget === b){ closePick(); return; }
		closePick(); pickTarget = b;
		var m = document.createElement('div'); m.className = 'pick-menu';
		b.getAttribute('data-pick').split('|').forEach(function(o){
			var p = o.split(':'), bt = document.createElement('button'); bt.type = 'button';
			bt.innerHTML = '<span class="badge ' + p[1] + '">' + p[0] + '</span>';
			if(p[0] === b.textContent.trim()) bt.className = 'on';
			bt.addEventListener('click', function(){
				b.className = 'badge ' + p[1] + ' pick'; b.textContent = p[0]; closePick();
				if(typeof showToast === 'function') showToast(p[0] + ' (으)로 변경 · 자동 저장');
			});
			m.appendChild(bt);
		});
		document.body.appendChild(m);
		var r = b.getBoundingClientRect();
		m.style.left = (r.left + window.scrollX) + 'px'; m.style.top = (r.bottom + window.scrollY + 2) + 'px';
	});
	document.addEventListener('keydown', function(e){ if(e.key === 'Escape') closePick(); });

	/* ---------- 사업자등록증 OCR : [data-biz-ocr] 에 파일 → 같은 scope 의 input[name=biz_*] 자동 입력 (데모: 샘플값) ---------- */
	var OCR_DEMO = {name: '(주)한빛교육', no: '123-45-67890', ceo: '박대표', type: '교육서비스', item: '학원, 온라인교육', zip: '06234', addr1: '서울특별시 강남구 테헤란로 123', addr2: '4층 (역삼동, 한빛빌딩)', email: 'tax@hanbit.co.kr'};
	$$('[data-biz-ocr]').forEach(function(w){
		var drop = w.querySelector('.drop'), file = w.querySelector('input[type=file]'), st = w.querySelector('.ocr-status');
		var scope = w.closest('[data-biz-scope]') || w.closest('form') || document;
		function run(f){
			if(!f) return;
			if(st){ st.hidden = false; st.querySelector('span').textContent = '판독 중… ' + f.name; }
			setTimeout(function(){
				var n = 0;
				Object.keys(OCR_DEMO).forEach(function(k){
					var el = scope.querySelector('input[name="biz_' + k + '"]'); if(!el) return;
					el.value = OCR_DEMO[k]; el.classList.add('ocr-filled'); n++;
					el.addEventListener('input', function(){ el.classList.remove('ocr-filled'); }, {once: true});
				});
				if(st) st.querySelector('span').textContent = '판독 완료 · ' + n + '개 항목 입력 · 국세청 조회: 계속사업자 (일치) · 노란 칸은 확인 후 저장';
				var up = scope.querySelector('.filebox .upload-name'); if(up && !up.value) up.value = f.name;
				if(typeof showToast === 'function') showToast('사업자등록증 판독 완료');
			}, 900);
		}
		if(file) file.addEventListener('change', function(){ run(file.files[0]); });
		if(drop){
			['dragenter', 'dragover'].forEach(function(ev){ drop.addEventListener(ev, function(e){ e.preventDefault(); drop.classList.add('over'); }); });
			['dragleave', 'drop'].forEach(function(ev){ drop.addEventListener(ev, function(e){ e.preventDefault(); drop.classList.remove('over'); }); });
			drop.addEventListener('drop', function(e){ run(e.dataTransfer.files[0]); });
		}
	});

	/* ---------- 회원 등록 : + 사업자 추가 ---------- */
	$$('[data-biz-add]').forEach(function(b){ b.addEventListener('click', function(e){ e.preventDefault(); var x = document.querySelector('[data-biz-extra]'); if(x){ x.hidden = false; b.hidden = true; } }); });

	/* ---------- 행 클릭 → 상세 : tr[data-href] (링크·버튼·입력 클릭은 제외) ---------- */
	document.addEventListener('click', function(e){
		var tr = e.target.closest('tr[data-href]'); if(!tr) return;
		if(e.target.closest('a,button,input,select,label,textarea,.badge.pick,.pick-menu')) return;
		location.href = tr.getAttribute('data-href');
	});

	/* ---------- 타입 선택 카드 (.type-pick label.on) ---------- */
	document.addEventListener('change', function(e){
		var l = e.target.closest('.type-pick label'); if(!l) return;
		$$('.type-pick label').forEach(function(x){ x.classList.toggle('on', x === l); });
	});

	/* ---------- 메모 위젯 (데모 : localStorage) ---------- */
	function renderMemo(){
		var list = $('#memo-list'); if(!list) return;
		var memos = store.get('memo', [
			{ t:'손해배상 자료 정리', d:'12-10' },
			{ t:'국립예술연합회 PHP 8 전환 일정 확인', d:'12-09' }
		]);
		list.innerHTML = memos.map(function(m, i){
			return '<li>'+m.t+'<small>'+m.d+' <a href="#" data-memo-del="'+i+'" class="fc-red">삭제</a></small></li>';
		}).join('') || '<li class="fc-gray">메모가 없습니다.</li>';
	}
	document.addEventListener('click', function(e){
		var add = e.target.closest('[data-memo-add]');
		if(add){
			e.preventDefault();
			var inp = $('#memo-input'); if(!inp || !inp.value.trim()) return;
			var memos = store.get('memo', []);
			var d = new Date();
			memos.unshift({ t: inp.value.trim(), d: ('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2) });
			store.set('memo', memos); inp.value = ''; renderMemo();
		}
		var del = e.target.closest('[data-memo-del]');
		if(del){
			e.preventDefault();
			var memos2 = store.get('memo', []);
			memos2.splice(parseInt(del.getAttribute('data-memo-del'), 10), 1);
			store.set('memo', memos2); renderMemo();
		}
	});
	document.addEventListener('keydown', function(e){
		if(e.target.id === 'memo-input' && e.key === 'Enter'){ e.preventDefault(); $('[data-memo-add]').click(); }
	});

	/* ---------- 입력 도움말 토글 : [data-help-toggle] → body.help-on ---------- */
	function applyHelp(){
		var on = store.get('help', false);
		document.body.classList.toggle('help-on', on);
		$$('[data-help-toggle]').forEach(function(b){ b.classList.toggle('on', on); });
	}
	document.addEventListener('click', function(e){
		var b = e.target.closest('[data-help-toggle]');
		if(!b) return;
		e.preventDefault();
		store.set('help', !store.get('help', false)); applyHelp();
	});

	/* ---------- 파일박스 ---------- */
	document.addEventListener('change', function(e){
		var f = e.target.closest('.filebox input[type=file]');
		if(!f) return;
		var name = f.files.length ? Array.prototype.map.call(f.files, function(x){ return x.name; }).join(', ') : '';
		var box = f.closest('.filebox');
		var u = $('.upload-name', box); if(u) u.value = name;
	});

	/* ---------- 데모용 : submit 막기 ---------- */
	document.addEventListener('submit', function(e){
		if(e.target.hasAttribute('data-demo')){ e.preventDefault(); alert('프론트 데모입니다. (서버 연동 전)'); }
	});

	document.addEventListener('DOMContentLoaded', function(){
		applyPanels(); renderMemo(); applyHelp();
	});

	/* ---------- 자체 달력 : input[data-date] 클릭 → .datepick ---------- */
	(function(){
		var pick = document.createElement('div'); pick.className = 'datepick'; document.body.appendChild(pick);
		var cur = null, y, m;
		var pad = function(n){ return (n < 10 ? '0' : '') + n; };
		var render = function(){
			var first = new Date(y, m, 1), last = new Date(y, m + 1, 0), today = new Date();
			var sel = cur && /^\d{4}-\d{2}-\d{2}$/.test(cur.value) ? cur.value : '';
			var h = '<div class="dp-head"><button type="button" data-dp="py">&laquo;</button><button type="button" data-dp="pm">&lsaquo;</button><b>' + y + '년 ' + (m + 1) + '월</b><button type="button" data-dp="nm">&rsaquo;</button><button type="button" data-dp="ny">&raquo;</button></div>';
			h += '<table><thead><tr><th class="sun">일</th><th>월</th><th>화</th><th>수</th><th>목</th><th>금</th><th class="sat">토</th></tr></thead><tbody><tr>';
			for(var i = 0; i < first.getDay(); i++) h += '<td></td>';
			for(var d = 1; d <= last.getDate(); d++){
				var ds = y + '-' + pad(m + 1) + '-' + pad(d), dow = (first.getDay() + d - 1) % 7;
				var cls = (dow === 0 ? 'sun' : dow === 6 ? 'sat' : '') + (ds === sel ? ' on' : '') + (y === today.getFullYear() && m === today.getMonth() && d === today.getDate() ? ' today' : '');
				h += '<td><button type="button" class="' + cls.trim() + '" data-dp-day="' + ds + '">' + d + '</button></td>';
				if(dow === 6 && d < last.getDate()) h += '</tr><tr>';
			}
			h += '</tr></tbody></table><div class="dp-foot"><button type="button" data-dp="today">오늘</button><button type="button" data-dp="clear">지우기</button></div>';
			pick.innerHTML = h;
		};
		var open = function(inp){
			cur = inp; var v = /^(\d{4})-(\d{2})-(\d{2})$/.exec(inp.value), t = new Date();
			y = v ? +v[1] : t.getFullYear(); m = v ? +v[2] - 1 : t.getMonth();
			render();
			var r = inp.getBoundingClientRect();
			pick.style.top = (r.bottom + window.scrollY + 4) + 'px';
			pick.style.left = Math.min(r.left + window.scrollX, window.innerWidth - 270) + 'px';
			pick.classList.add('on');
		};
		var close = function(){ pick.classList.remove('on'); cur = null; };
		document.addEventListener('click', function(e){
			var inp = e.target.closest('input[data-date]');
			if(inp){ if(cur === inp) return; open(inp); return; }
			if(!e.target.closest('.datepick')){ close(); return; }
			var b = e.target.closest('button'); if(!b) return;
			var a = b.getAttribute('data-dp'), day = b.getAttribute('data-dp-day');
			if(day){ cur.value = day; cur.dispatchEvent(new Event('change', { bubbles:true })); close(); }
			else if(a === 'pm'){ m--; if(m < 0){ m = 11; y--; } render(); }
			else if(a === 'nm'){ m++; if(m > 11){ m = 0; y++; } render(); }
			else if(a === 'py'){ y--; render(); }
			else if(a === 'ny'){ y++; render(); }
			else if(a === 'today'){ var t = new Date(); cur.value = t.getFullYear() + '-' + pad(t.getMonth() + 1) + '-' + pad(t.getDate()); cur.dispatchEvent(new Event('change', { bubbles:true })); close(); }
			else if(a === 'clear'){ cur.value = ''; close(); }
		});
		document.addEventListener('keydown', function(e){ if(e.key === 'Escape') close(); });
	})();

	/* ---------- 목록 정렬 : th 클릭 → 오름차순 ↔ 내림차순 (클라이언트 정렬) ---------- */
	$$('.list-table thead th').forEach(function(th){
		if(th.querySelector('input') || !th.textContent.trim() || th.hasAttribute('data-nosort')) return;
		th.setAttribute('data-sort', '');
	});
	document.addEventListener('click', function(e){
		var th = e.target.closest('.list-table thead th[data-sort]'); if(!th) return;
		var table = th.closest('table'), tbody = table.querySelector('tbody'); if(!tbody) return;
		var idx = Array.prototype.indexOf.call(th.parentNode.children, th);
		var dir = th.classList.contains('asc') ? 'desc' : 'asc';
		$$('thead th', table).forEach(function(x){ x.classList.remove('asc', 'desc'); });
		th.classList.add(dir);
		var num = function(t){ var n = t.replace(/[^\d.-]/g, ''); return n !== '' && !isNaN(n) && /^[\s\d,.\-원건개%:]*$/.test(t) ? parseFloat(n) : null; };
		var rows = $$('tr', tbody).filter(function(r){ return !r.classList.contains('empty'); });
		rows.sort(function(a, b){
			var ta = (a.children[idx] || {}).textContent || '', tb = (b.children[idx] || {}).textContent || '';
			ta = ta.trim(); tb = tb.trim();
			var na = num(ta), nb = num(tb), c;
			if(na !== null && nb !== null) c = na - nb; else c = ta.localeCompare(tb, 'ko');
			return dir === 'asc' ? c : -c;
		});
		rows.forEach(function(r){ tbody.appendChild(r); });
	});

	/* ---------- 코멘트 : ⋮ 표시 옵션 / 자주 쓰는 메시지 ---------- */
	document.addEventListener('click', function(e){
		var t = e.target.closest('[data-opt-toggle]');
		if(t){ e.preventDefault(); t.parentNode.classList.toggle('on'); return; }
		if(!e.target.closest('.opt-menu')) $$('.opt-menu.on').forEach(function(m){ m.classList.remove('on'); });
	});
	document.addEventListener('change', function(e){
		var f = e.target.closest('[data-cmt-filter]'); if(!f) return;
		var kind = f.getAttribute('data-cmt-filter'), side = f.closest('.view-side') || document;
		$$('.comment-list li', side).forEach(function(li){
			var k = li.classList.contains('cus') ? 'cus' : li.classList.contains('private') ? 'private' : li.classList.contains('sys') ? 'sys' : 'staff';
			if(k === kind) li.style.display = f.checked ? '' : 'none';
		});
	});
	document.addEventListener('click', function(e){
		var li = e.target.closest('#pop-cmt-tpl .tpl-list li'); 
		if(li){
			var ta = $('[data-comment-box] textarea'); if(ta){ ta.value = li.getAttribute('data-tpl'); ta.dispatchEvent(new Event('input', {bubbles:true})); ta.focus(); }
			closePop($('#pop-cmt-tpl')); return;
		}
		if(e.target.closest('[data-tpl-save]')){
			var ta2 = $('[data-comment-box] textarea'), txt = ta2 ? ta2.value.trim() : '';
			if(!txt){ showToast('먼저 코멘트 내용을 입력하세요'); return; }
			var ul = $('#pop-cmt-tpl .tpl-list'), el = document.createElement('li');
			el.setAttribute('data-tpl', txt); el.innerHTML = '<b>' + txt.slice(0, 12) + '</b><span>' + txt + '</span><button type="button" class="btn-main small">선택</button>';
			ul.insertBefore(el, ul.firstChild); showToast('메시지로 저장했습니다');
		}
	});

	/* ---------- 상세 바로가기(.jump) : 스크롤 위치 표시 ---------- */
	var jump = $('.jump');
	if(jump){
		var secs = $$('.sec[id]');
		var mark = function(){
			var y = window.scrollY + 160, cur = secs[0];
			secs.forEach(function(sc){ if(sc.offsetTop <= y) cur = sc; });
			$$('a', jump).forEach(function(a){ a.classList.toggle('on', cur && a.getAttribute('href') === '#' + cur.id); });
		};
		window.addEventListener('scroll', mark); mark();
	}

	/* ---------- 문서 구성 프리셋 : 버튼 → 섹션 체크 일괄 세팅 ---------- */
	document.addEventListener('click', function(e){
		var b = e.target.closest('[data-doc-preset] button'); if(!b) return;
		var on = b.getAttribute('data-secs').split('|'), box = b.closest('.box');
		$$('button', b.parentNode).forEach(function(x){ x.classList.toggle('on', x === b); });
		$$('input[data-sec]', box).forEach(function(c){ c.checked = on.indexOf(c.getAttribute('data-sec')) >= 0; });
	});
})();
