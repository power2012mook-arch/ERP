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

	/* ---------- 레이어 팝업 : [data-pop="#id"] / .pop-close / .popup-bg ---------- */
	function openPop(id){
		var p = $(id); if(!p) return;
		p.classList.add('on'); document.body.classList.add('pop-open');
	}
	function closePop(p){
		p.classList.remove('on');
		if(!$('.popup-wrap.on')) document.body.classList.remove('pop-open');
	}
	document.addEventListener('click', function(e){
		var o = e.target.closest('[data-pop]');
		if(o){ e.preventDefault(); openPop(o.getAttribute('data-pop')); return; }
		var c = e.target.closest('.pop-close, .popup-bg, [data-pop-close]');
		if(c){ e.preventDefault(); closePop(c.closest('.popup-wrap')); }
	});
	document.addEventListener('keydown', function(e){
		if(e.key === 'Escape') $$('.popup-wrap.on').forEach(closePop);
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
		document.addEventListener('keydown', function(e){
			if(e.key === '/' && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)){ e.preventDefault(); gsIn.focus(); gsIn.select(); }
		});
		document.addEventListener('click', function(e){ if(!e.target.closest('#header .gsearch')) gsShow(false); });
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
		document.body.classList.toggle('lpanel-off', !cfg.lpanel);
		document.body.classList.toggle('rpanel-off', !cfg.rpanel);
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
	/* 위젯 설정 팝업 저장 */
	document.addEventListener('click', function(e){
		var s = e.target.closest('[data-widget-save]');
		if(!s) return;
		e.preventDefault();
		var cfg = store.get('panel', { lpanel:true, rpanel:true, widgets:{} });
		$$('#pop-widget input[data-widget-id]').forEach(function(c){
			cfg.widgets[c.getAttribute('data-widget-id')] = c.checked;
		});
		cfg.lpanel = $('#pop-widget input[name=use_lpanel]').checked;
		cfg.rpanel = $('#pop-widget input[name=use_rpanel]').checked;
		store.set('panel', cfg); applyPanels();
		closePop($('#pop-widget'));
	});
	function fillWidgetPop(){
		var pop = $('#pop-widget'); if(!pop) return;
		var cfg = store.get('panel', { lpanel:true, rpanel:true, widgets:{} });
		$$('#pop-widget input[data-widget-id]').forEach(function(c){
			var on = cfg.widgets[c.getAttribute('data-widget-id')];
			c.checked = (on !== false);
		});
		var l = $('#pop-widget input[name=use_lpanel]'), r = $('#pop-widget input[name=use_rpanel]');
		if(l) l.checked = !!cfg.lpanel; if(r) r.checked = !!cfg.rpanel;
	}
	document.addEventListener('click', function(e){
		if(e.target.closest('[data-pop="#pop-widget"]')) fillWidgetPop();
	});

	/* ---------- 메모 위젯 (데모 : localStorage) ---------- */
	function renderMemo(){
		var list = $('#memo-list'); if(!list) return;
		var memos = store.get('memo', [
			{ t:'KT 손해배상 자료 정리', d:'12-10' },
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
})();
