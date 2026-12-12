/* CXC merch: fills the top bar (<header class="cxnav">, styled by nav.css) from pages.js, so every merch page
   shows the same bar with its own page marked. The bar stays on one row: when it runs out of room it first
   drops the "All merch" label (the logo still goes home), then uses each page's short name, and only then
   lets the page names scroll sideways. */
(function(){
  var bar=document.querySelector('header.cxnav');if(!bar)return;
  var here=bar.getAttribute('data-here')||decodeURIComponent(location.pathname.split('/').pop())||'index.html';
  var P=(Array.isArray(window.CXC_PAGES)?window.CXC_PAGES:[]).filter(function(p){return p&&p.href});
  var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
  var MARK='<svg viewBox="0 0 559 163" aria-hidden="true" focusable="false"><path d="M10,0H163A10,10 0 0 1 173,10V64A4,4 0 0 1 169,68H44A8,8 0 0 0 36,76V87A8,8 0 0 0 44,95H169A4,4 0 0 1 173,99V153A10,10 0 0 1 163,163H10A10,10 0 0 1 0,153V10A10,10 0 0 1 10,0Z"/><path transform="translate(193 0)" d="M10,0H68A4,4 0 0 1 72,4V38A8,8 0 0 0 80,46H94A8,8 0 0 0 102,38V4A4,4 0 0 1 106,0H163A10,10 0 0 1 173,10V64A4,4 0 0 1 169,68H131A8,8 0 0 0 123,76V87A8,8 0 0 0 131,95H169A4,4 0 0 1 173,99V153A10,10 0 0 1 163,163H106A4,4 0 0 1 102,159V125A8,8 0 0 0 94,117H80A8,8 0 0 0 72,125V159A4,4 0 0 1 68,163H10A10,10 0 0 1 0,153V99A4,4 0 0 1 4,95H42A8,8 0 0 0 50,87V76A8,8 0 0 0 42,68H4A4,4 0 0 1 0,64V10A10,10 0 0 1 10,0Z"/><path transform="translate(386 0)" d="M10,0H163A10,10 0 0 1 173,10V64A4,4 0 0 1 169,68H44A8,8 0 0 0 36,76V87A8,8 0 0 0 44,95H169A4,4 0 0 1 173,99V153A10,10 0 0 1 163,163H10A10,10 0 0 1 0,153V10A10,10 0 0 1 10,0Z"/></svg>';
  var name=function(p){var t=p.title||p.href;return '<span class="t">'+esc(t)+'</span><span class="s" aria-hidden="true">'+esc(p.short||t)+'</span>'};
  var tabs=P.map(function(p){return p.href===here?'<span aria-current="page">'+name(p)+'</span>':'<a href="'+esc(p.href)+'">'+name(p)+'</a>'}).join('');
  bar.innerHTML='<a class="cxnav-home" href="index.html">'+MARK+'<span class="t">All merch</span></a>'
    +(tabs?'<nav class="cxnav-tabs" aria-label="Merch pages">'+tabs+'</nav>':'');
  var nav=bar.querySelector('.cxnav-tabs'),home=bar.querySelector('.cxnav-home'),M=['m1','m2','m3'];if(!nav)return;

  // do the page names run past the bar's edge, or into the logo?
  function over(){
    var b=bar.getBoundingClientRect();if(!b.width)return false;
    var t=nav.getBoundingClientRect();
    return t.right>b.right-parseFloat(getComputedStyle(bar).paddingRight)+.5||t.left<home.getBoundingClientRect().right+8;
  }
  function edges(){var x=nav.scrollLeft,m=nav.scrollWidth-nav.clientWidth;nav.classList.toggle('start',x<2);nav.classList.toggle('end',x>m-2)}
  function fit(){
    M.forEach(function(m){bar.classList.remove(m)});
    for(var i=0;i<M.length&&over();i++)bar.classList.add(M[i]);
    // scrolling: start with this page's name in view
    var c=nav.querySelector('[aria-current]');
    if(c&&bar.classList.contains('m3'))nav.scrollLeft=Math.max(0,c.offsetLeft+c.offsetWidth/2-nav.clientWidth/2);
    edges();
  }
  nav.addEventListener('scroll',edges,{passive:true});
  fit();
  if(window.ResizeObserver)new ResizeObserver(fit).observe(bar);else addEventListener('resize',fit);
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);
})();
