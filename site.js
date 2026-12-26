/* Shared navigation, theme and framework controls. */
(function(){
  'use strict';
  var root=document.documentElement;
  var bar=document.querySelector('.statusbar');
  var menu=document.getElementById('menuToggle');
  var nav=document.getElementById('siteNav');
  if(bar&&menu&&nav){
    var narrow=matchMedia('(max-width: 1039px)');
    function offset(){
      if(!bar.classList.contains('nav-open')){
        root.style.setProperty('--nav-offset',Math.ceil(bar.getBoundingClientRect().height+12)+'px');
      }
    }
    function setOpen(open,restore){
      var expanded=narrow.matches&&open;
      bar.classList.toggle('nav-open',expanded);
      menu.setAttribute('aria-expanded',String(expanded));
      menu.textContent=expanded?'Close':'Menu';
      offset();
      if(restore)menu.focus();
    }
    function resize(){
      var inside=nav.contains(document.activeElement);
      if(!narrow.matches||!bar.classList.contains('nav-open'))setOpen(false,narrow.matches&&inside);
      offset();
    }
    menu.hidden=false;
    bar.classList.add('nav-enhanced');
    setOpen(false);
    menu.addEventListener('click',function(){setOpen(!bar.classList.contains('nav-open'));});
    nav.addEventListener('click',function(e){
      var link=e.target.closest('a');
      if(!link||!narrow.matches)return;
      setOpen(false);
      var href=link.getAttribute('href')||'';
      if(href.charAt(0)==='#'){
        var target=document.getElementById(href.slice(1));
        if(target){target.setAttribute('tabindex','-1');target.focus({preventScroll:true});}
      }
    });
    document.addEventListener('keydown',function(e){
      if(e.key==='Escape'&&bar.classList.contains('nav-open'))setOpen(false,true);
    });
    document.addEventListener('pointerdown',function(e){
      if(bar.classList.contains('nav-open')&&!bar.contains(e.target))setOpen(false,nav.contains(document.activeElement));
    });
    if(narrow.addEventListener)narrow.addEventListener('change',resize);
    else if(narrow.addListener)narrow.addListener(resize);
    window.addEventListener('resize',resize);
    if('ResizeObserver' in window)new ResizeObserver(offset).observe(bar);
    window.addEventListener('load',offset,{once:true});
  }
  var theme=document.getElementById('themeToggle');
  if(theme){
    function label(){
      var light=root.getAttribute('data-theme')==='light';
      theme.textContent=light?'\u263e dark':'\u2600 light';
      theme.setAttribute('aria-label',light?'Switch to dark mode':'Switch to light mode');
      var meta=document.querySelector('meta[name="theme-color"]');
      if(meta)meta.setAttribute('content',light?'#f6f7f9':'#0e1116');
    }
    theme.hidden=false;
    label();
    theme.addEventListener('click',function(){
      var next=root.getAttribute('data-theme')==='light'?'dark':'light';
      root.setAttribute('data-theme',next);
      try{localStorage.setItem('theme',next);}catch(e){}
      label();
    });
  }
  var track=document.getElementById('fwTrack');
  var prev=document.getElementById('fwPrev'),next=document.getElementById('fwNext');
  var hint=document.getElementById('fwHint');
  if(track&&prev&&next&&hint){
    var slides=Array.from(track.querySelectorAll('.slide'));
    var dots=Array.from(document.querySelectorAll('#frameworks .cdot'));
    var index=0;
    function go(n){
      index=Math.max(0,Math.min(slides.length-1,n));
      slides.forEach(function(slide,i){slide.hidden=i!==index;});
      dots.forEach(function(dot,i){
        dot.classList.toggle('active',i===index);
        dot.setAttribute('aria-pressed',String(i===index));
      });
      prev.disabled=index===0;
      next.disabled=index===slides.length-1;
      next.classList.toggle('dim',next.disabled);
      hint.textContent='Framework '+(index+1)+' of '+slides.length+': '+slides[index].querySelector('.slide-title').textContent;
    }
    if(slides.length){
      prev.addEventListener('click',function(){go(index-1);});
      next.addEventListener('click',function(){go(index+1);});
      dots.forEach(function(dot,i){dot.addEventListener('click',function(){go(i);});});
      track.classList.remove('no-js');
      document.querySelector('#frameworks .carousel-nav').hidden=false;
      hint.hidden=false;
      go(0);
    }
  }
})();

/* Opt-in local engagement counters; no network requests or personal identifiers. */
(function(){
'use strict';
const key='portfolio-local-counts-v1', names=['visits','cases','resume','contact'];
const empty=()=>({enabled:false,counts:{visits:0,cases:0,resume:0,contact:0}});
function read(){try{const raw=JSON.parse(localStorage.getItem(key)||'null');if(!raw||raw.enabled!==true)return empty();const result=empty();result.enabled=true;for(const n of names){const v=raw.counts&&raw.counts[n];result.counts[n]=Number.isSafeInteger(v)&&v>=0?v:0;}return result;}catch(e){return empty();}}
function save(s){try{localStorage.setItem(key,JSON.stringify(s));window.dispatchEvent(new Event('portfolio-count-change'));return true;}catch(e){return false;}}
function add(n){const s=read();if(s.enabled&&names.includes(n)&&s.counts[n]<Number.MAX_SAFE_INTEGER){s.counts[n]++;save(s);}}
window.portfolioLocalCounts={read,enable:function(){const s=read();if(s.enabled)return true;s.enabled=true;return save(s);},clear:function(){try{localStorage.removeItem(key);}catch(e){}window.dispatchEvent(new Event('portfolio-count-change'));}};
add('visits');if(location.pathname.includes('/case-studies/'))add('cases');
document.addEventListener('click',function(e){const a=e.target.closest&&e.target.closest('a[href]');if(!a)return;const href=a.getAttribute('href')||'';if(/Edward_Felicia_Resume\.pdf(?:$|[?#])/i.test(href))add('resume');else if(/^mailto:/i.test(href)||/^https:\/\/mail\.google\.com\/mail\//i.test(href))add('contact');});
})();

/* Optional clipboard enhancement. The visible address and native/browser links work without JS. */
(function(){
  document.querySelectorAll('[data-copy-email]').forEach(function(button){
    var group=button.closest('.email-options');
    var status=group&&group.querySelector('.email-copy-status');
    if(!status)return;
    button.hidden=false;
    button.addEventListener('click',async function(){
      var address=button.getAttribute('data-copy-email');
      try{
        if(!navigator.clipboard||!navigator.clipboard.writeText)throw new Error('Clipboard unavailable');
        await navigator.clipboard.writeText(address);
        status.textContent='Email address copied.';
      }catch(error){
        status.textContent='Copy the email address shown above manually.';
      }
    });
  });
})();

/* Local, advisory email spelling check. Never intercept the native form post. */
(function(){
 var field=document.getElementById('inquiry-email'), notice=document.getElementById('inquiry-email-warning');
 if(!field||!notice)return;
 var typos={'gmial.com':'gmail.com','gmai.com':'gmail.com','gmail.con':'gmail.com','gmail.co':'gmail.com','gmal.com':'gmail.com','yaho.com':'yahoo.com','yahoo.con':'yahoo.com','hotmial.com':'hotmail.com','outlok.com':'outlook.com','outlook.con':'outlook.com'};
 function check(){var parts=field.value.trim().split('@'), domain=parts.length===2?parts[1].toLowerCase():'';var suggestion=Object.prototype.hasOwnProperty.call(typos,domain)?typos[domain]:'';notice.textContent=suggestion?'Check your email domain. Did you mean '+suggestion+'?':'';}
 field.addEventListener('blur',check);field.addEventListener('input',function(){if(notice.textContent)check();});
})();
